"""
InfraSentinel - AI-Powered Infrastructure Monitoring System
Flask application: HTML/CSS/JS frontend + JSON API.

Runs locally (`python app.py`) and on Vercel (zero-config Flask, `app` export).
"""

import json
import os
import re
import threading
from datetime import datetime

from flask import Flask, jsonify, render_template, request, send_file
import io

from core.agent import ai_available, run_audit
from core.analytics import summarize
from core.detector import DEFECT_CLASSES, class_names, detect, load_image, pretty_type, severity_for
from core.report import build_pdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_dotenv(path=os.path.join(BASE_DIR, ".env")):
    """Minimal .env loader for local development (Vercel injects env vars itself)."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()

ON_VERCEL = bool(os.environ.get("VERCEL"))
# Vercel's filesystem is read-only except /tmp (which is ephemeral).
DATA_DIR = "/tmp/infrasentinel" if ON_VERCEL else os.path.join(BASE_DIR, "data")
CONTACTS_FILE = os.path.join(DATA_DIR, "contacts.json")
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
MAX_UPLOAD_MB = 4  # Vercel caps request bodies at 4.5MB; the browser downsizes images first
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_MB * 1024 * 1024
contacts_lock = threading.Lock()


def _clamp(value, default, lo=0.05, hi=0.95):
    try:
        return min(max(float(value), lo), hi)
    except (TypeError, ValueError):
        return default


def _sanitize_scan(raw):
    """Rebuild a scan from client-supplied JSON, keeping only well-typed fields."""
    if not isinstance(raw, dict):
        raise ValueError("Invalid scan payload.")
    names = set(class_names().values())
    size = raw.get("image_size") or [0, 0]
    w, h = int(size[0]), int(size[1])
    if not (0 < w <= 10000 and 0 < h <= 10000):
        raise ValueError("Invalid image size.")
    dets = []
    for i, d in enumerate((raw.get("detections") or [])[:300], 1):
        t = str(d.get("type", ""))
        if t not in names:
            continue
        conf = _clamp(d.get("confidence"), 0.0, 0.0, 1.0)
        box = [float(v) for v in (d.get("box") or [0, 0, 0, 0])[:4]]
        dets.append({
            "id": i, "type": t, "label": pretty_type(t), "is_defect": t in DEFECT_CLASSES,
            "confidence": round(conf, 4), "severity": severity_for(conf), "box": box,
            "area_pct": round(_clamp(d.get("area_pct"), 0.0, 0.0, 100.0), 2),
        })
    return {
        "filename": str(raw.get("filename") or "")[:120],
        "confidence_threshold": _clamp(raw.get("confidence_threshold"), 0.25),
        "detections": dets,
        "summary": summarize(dets, w, h),
    }


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html", active="home")


@app.route("/contact")
def contact():
    return render_template("contact.html", active="contact")


# ---------------------------------------------------------------------------
# API
# ---------------------------------------------------------------------------

@app.get("/api/health")
def health():
    try:
        names = class_names()
        return jsonify(status="ok", classes=len(names), ai_agent=ai_available())
    except FileNotFoundError as e:
        return jsonify(status="error", error=str(e)), 500


@app.post("/api/detect")
def api_detect():
    file = request.files.get("image")
    if not file or not file.filename:
        return jsonify(error="No image uploaded."), 400
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXTENSIONS and file.mimetype not in ("image/jpeg", "image/png", "image/webp"):
        return jsonify(error="Unsupported file type. Use JPG, PNG or WebP."), 400

    conf = _clamp(request.form.get("confidence"), 0.25)
    try:
        img = load_image(file.read())
    except Exception:
        return jsonify(error="Could not read that image."), 400

    try:
        detections = detect(img, conf)
    except FileNotFoundError as e:
        return jsonify(error=str(e)), 500
    except Exception as e:
        app.logger.exception("detection failed")
        return jsonify(error=f"Detection failed: {e}"), 500

    w, h = img.size
    return jsonify(
        filename=(request.form.get("filename") or file.filename)[:120],
        confidence_threshold=conf,
        image_size=[w, h],
        detections=detections,
        summary=summarize(detections, w, h),
        scanned_at=datetime.now().isoformat(timespec="seconds"),
    )


@app.post("/api/audit")
def api_audit():
    data = request.get_json(silent=True) or {}
    try:
        scan = _sanitize_scan(data.get("scan"))
    except (ValueError, TypeError, IndexError) as e:
        return jsonify(error=str(e)), 400
    result = run_audit(scan)
    return jsonify(result)


@app.post("/api/report")
def api_report():
    data = request.get_json(silent=True) or {}
    try:
        scan = _sanitize_scan(data.get("scan"))
    except (ValueError, TypeError, IndexError) as e:
        return jsonify(error=str(e)), 400

    audit = data.get("audit")
    if isinstance(audit, dict) and isinstance(audit.get("report"), dict):
        report = dict(audit["report"])
        report["_mode"] = audit.get("mode")
    else:
        report = None

    try:
        pdf_bytes, report_id = build_pdf(scan, report, data.get("image"))
    except Exception as e:
        app.logger.exception("pdf failed")
        return jsonify(error=f"Could not build PDF: {e}"), 500

    return send_file(io.BytesIO(pdf_bytes), mimetype="application/pdf", as_attachment=True,
                     download_name=f"InfraSentinel-Audit-{report_id}.pdf")


@app.post("/api/contact")
def submit_contact():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    subject = str(data.get("subject", "")).strip()
    message = str(data.get("message", "")).strip()

    errors = {}
    if not name or len(name) > 100:
        errors["name"] = "Please enter your name."
    if not EMAIL_RE.match(email) or len(email) > 200:
        errors["email"] = "Please enter a valid email address."
    if len(subject) > 150:
        errors["subject"] = "Subject is too long."
    if len(message) < 10 or len(message) > 5000:
        errors["message"] = "Message must be between 10 and 5000 characters."
    if errors:
        return jsonify(ok=False, errors=errors), 400

    entry = {
        "name": name,
        "email": email,
        "subject": subject or "General enquiry",
        "message": message,
        "received_at": datetime.now().isoformat(timespec="seconds"),
    }
    # Always log, so submissions are visible in hosting logs even where disk is ephemeral.
    print("[contact] " + json.dumps(entry, ensure_ascii=False))
    with contacts_lock:
        try:
            os.makedirs(DATA_DIR, exist_ok=True)
            try:
                with open(CONTACTS_FILE, encoding="utf-8") as f:
                    contacts = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError):
                contacts = []
            contacts.append(entry)
            with open(CONTACTS_FILE, "w", encoding="utf-8") as f:
                json.dump(contacts, f, indent=2, ensure_ascii=False)
        except OSError as e:
            app.logger.warning("could not persist contact: %s", e)

    return jsonify(ok=True, message=f"Thanks {name}, we'll get back to you soon.")


@app.errorhandler(413)
def too_large(_):
    return jsonify(error=f"File too large. Max {MAX_UPLOAD_MB}MB."), 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
