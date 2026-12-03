# 🛡️ InfraSentinel - AI-Powered Infrastructure Monitoring System

> **Production-Grade Infrastructure Defect Detection using YOLOv8 Deep Learning**

[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-00FFFF?style=for-the-badge&logo=YOLO&logoColor=black)](https://github.com/ultralytics/ultralytics)
[![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)](https://azure.microsoft.com/)
[![Live Demo](https://img.shields.io/badge/Live-Demo-success?style=for-the-badge)](https://infrasentinel-henna.vercel.app/)

---

## 🎥 Demo & Presentation

**🌐 Live Application**: [InfraSentinel - Try Now](https://infrasentinel-henna.vercel.app/)

**📺 YouTube Demo**: [Watch Full Explanation](https://youtu.be/-8m1WSTEQro)

**🏆 Hackathon**: This project was presented at **Google Cloud Hackathon 2025**

---

## 📋 Table of Contents
- [Overview](#-overview)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Quick Start](#-quick-start)
- [Project Structure](#-project-structure)
- [Usage Guide](#-usage-guide)
- [Architecture Highlights](#-architecture-highlights)
- [Model Information](#-model-information)
- [Deployment](#-deployment)
- [Team](#-team)
- [Contributing](#-contributing)

---

## 🎯 Overview

**InfraSentinel** is an advanced AI-powered infrastructure monitoring system designed to detect and analyze structural defects in real-time. Built with cutting-edge YOLOv8 technology, InfraSentinel provides comprehensive defect detection, analytics, and reporting capabilities for critical infrastructure monitoring.

This project was developed and presented at the **Google Cloud Hackathon 2025**, showcasing innovative use of AI and cloud technologies for smart infrastructure management.

### ✨ Key Features

- 🔍 **Real-time Defect Detection** - Instant identification of cracks, structural damage, and anomalies
- 📊 **Advanced Analytics** - Comprehensive confidence metrics and severity analysis
- 📈 **Trend Analysis** - Historical tracking and pattern recognition
- 🎨 **Premium UI/UX** - Modern, responsive interface with dark mode aesthetics
- ⚡ **High Performance** - Optimized for speed with model caching and efficient processing
- 📱 **Responsive Design** - Works seamlessly across all devices
- 🤖 **YOLOv8 AI Model** - State-of-the-art object detection technology
- 📉 **Interactive Visualizations** - Chart.js-powered charts and graphs
- 🤖 **AI Audit Agent** - Tool-using LLM agent investigates each scan and writes a prioritised audit
- 📄 **PDF Reports** - One-click downloadable audit report with annotated image, findings and action plan
- ✉️ **Contact Page** - Validated contact form backed by a Flask API

---

## 🛠️ Technology Stack

### **AI/ML Core**
- **Deep Learning**: YOLOv8 (trained with Ultralytics, served as ONNX)
- **Inference**: ONNX Runtime + NumPy (no PyTorch at runtime)
- **Image Processing**: Pillow
- **AI Agent**: OpenAI-compatible chat completions with function calling
- **PDF**: fpdf2
- **Model**: Custom-trained infrastructure detection model

### **Backend & Framework**
- **Language**: Python 3.8+
- **Framework**: Flask (JSON API + Jinja templates)
- **Frontend**: HTML, CSS, vanilla JavaScript
- **Data Visualization**: Chart.js
- **Data Processing**: NumPy

### **Cloud & Deployment**
- **Platform**: Vercel (serverless Python), or any Python host
- **Presented at**: Google Cloud Hackathon 2025
- **Scalability**: Cloud-native architecture

### **Key Libraries**
```
flask >= 3.0.0
onnxruntime >= 1.18.0
numpy >= 1.26.0
pillow >= 10.0.0
fpdf2 >= 2.7.9
requests >= 2.31.0
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (optional)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/eranix04/Infrasentinel.git
   cd Infrasentinel
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the AI agent (optional)**
   ```bash
   echo "LLM_API_KEY=your-key" > .env
   ```
   Without a key the app still works and produces a rule-based audit.

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and navigate to `http://localhost:5000`

### Or Try the Live Demo
Visit our deployed application: [InfraSentinel Live](https://infrasentinel-henna.vercel.app/)

---

## 🏗️ Project Structure

```
infrasentinel/
│
├── app.py                       # Flask app: pages + JSON API ✅
├── vercel.json                  # Vercel function config
│
├── models/
│   ├── microsoft_infra.onnx     # Deployed model (ONNX) ✅
│   └── microsoft_infra.pt       # Original PyTorch weights (training/export only)
│
├── core/
│   ├── detector.py             # ONNX inference, letterbox, NMS
│   ├── analytics.py            # Stats, risk score, cost heuristics
│   ├── agent.py                # Tool-using AI audit agent (+ rule-based fallback)
│   └── report.py               # PDF audit report
│
├── templates/                   # base.html, index.html, contact.html
├── static/
│   ├── css/style.css
│   ├── js/main.js              # Viewer, detection, agent UI, PDF, history
│   ├── js/contact.js
│   └── samples/                # Sample images (Wikimedia Commons, see credits)
│
├── requirements.txt            # Python dependencies
├── runtime.txt                 # Python version specification
├── README.md                   # Project documentation
└── .gitignore                  # Git ignore rules
```

---

## 💻 Usage Guide

### Basic Workflow

1. **Upload Image**
   - Click on the upload section
   - Select an infrastructure image (JPG, JPEG, or PNG)
   - Maximum file size: 10MB

2. **Adjust Settings**
   - Use the slider to adjust the detection confidence threshold
   - Higher values (0.7-0.9) = more strict detection
   - Lower values (0.3-0.5) = more sensitive detection
   - Recommended: 0.5 for balanced results

3. **View Results**
   - **Side-by-side comparison**: Original vs. Detection
   - **Detailed detection table**: All detected defects with confidence scores
   - **Interactive analytics charts**: 
     - Confidence distribution
     - Severity analysis
     - Type distribution
   - **Confidence statistics**: Mean, max, min, standard deviation

4. **Track History**
   - View recent detection history (last 10 scans)
   - Analyze detection trends over time
   - Monitor system statistics

### Advanced Features

- **Severity Analysis**: Automatic categorization (High/Medium/Low)
  - High: Confidence > 80%
  - Medium: Confidence 60-80%
  - Low: Confidence < 60%

- **Type Distribution**: Breakdown by defect types
- **Trend Visualization**: Historical pattern analysis
- **Real-time Processing**: Instant results with optimized inference

---

## 🏆 Architecture Highlights

### Why This Structure is Production-Grade

✅ **Modular Design**
- Clean separation of concerns (core, templates, static)
- Easy to maintain and extend
- Scalable architecture
- Industry-standard organization

✅ **Professional Organization**
- Clear naming conventions
- Comprehensive documentation
- Type-safe code structure
- Reusable components

✅ **Competition-Ready**
- Google Cloud Hackathon compliant
- Easy to explain in presentations
- Demonstrates software engineering best practices
- Cloud-native deployment

✅ **Performance Optimized**
- ONNX model loaded once per process; preprocessing matches OpenCV so results match the PyTorch model
- Efficient file handling with temporary storage
- Optimized image processing pipeline
- Fast inference with YOLOv8

---

## 🎨 UI/UX Design

### Design Philosophy

- **Modern Aesthetics**: Gradient backgrounds, glassmorphism effects
- **Dark Mode**: Eye-friendly color scheme for extended use
- **Interactive Charts**: Chart.js-powered visualizations
- **Responsive Layout**: Adapts to all screen sizes
- **Premium Feel**: Professional-grade interface
- **Intuitive Navigation**: User-friendly controls

### Color Palette

- **Primary**: `#667eea` (Indigo)
- **Secondary**: `#764ba2` (Purple)
- **Success**: `#22c55e` (Green)
- **Warning**: `#f59e0b` (Amber)
- **Danger**: `#ef4444` (Red)
- **Background**: Dark gradient (`#0f0c29` → `#302b63` → `#24243e`)

---

## 📊 Model Information

### Microsoft Infrastructure Model (`microsoft_infra.pt`)

- **Type**: YOLOv8 Custom Trained
- **Purpose**: Infrastructure defect detection
- **Detectable Classes**: 
  - Cracks (structural and surface)
  - Concrete damage
  - Corrosion
  - Surface defects
  - Structural anomalies
- **Input Size**: 1024x1024 pixels
- **Performance**: Optimized for real-time inference
- **Accuracy**: High precision for infrastructure monitoring

### Base Model (`yolov8s.pt`)

- **Type**: YOLOv8 Small
- **Purpose**: General object detection (backup/testing)
- **Size**: ~22MB
- **Speed**: Fast inference (~50ms per image)
- **Use Case**: Fallback and testing scenarios

---

## 🌐 Deployment

### Vercel (Current Deployment)

```bash
vercel link
vercel env add LLM_API_KEY production   # AI agent key (optional)
vercel --prod
```

- The browser downsizes images to 1600px before upload (Vercel limits request bodies to 4.5MB).
- Scan history lives in the browser (localStorage). Contact submissions are written to the function logs (and `/tmp`, which is not persistent); connect a database for durable storage.

### Re-exporting the model

```bash
pip install ultralytics onnx onnxslim
yolo export model=models/microsoft_infra.pt format=onnx imgsz=1024 opset=17 simplify=True
```

### Azure Deployment (Alternative)

1. Create Azure Web App
2. Configure Python runtime (3.8+)
3. Deploy via GitHub Actions
4. Scale as needed with Azure App Service

### Docker Deployment (Optional)

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

RUN pip install --no-cache-dir gunicorn
EXPOSE 8000

# Run application
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:8000", "app:app"]
```

**Build and Run:**
```bash
docker build -t infrasentinel .
docker run -p 8000:8000 infrasentinel
```

---

## 🎓 Configuration

### API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| `GET` | `/` | Detection dashboard |
| `GET` | `/contact` | Contact page |
| `GET` | `/api/health` | Model and AI agent status |
| `POST` | `/api/detect` | Multipart `image` + `confidence` → detections with boxes, summary, risk score |
| `POST` | `/api/audit` | JSON `scan` → AI agent audit report + tool-call trace |
| `POST` | `/api/report` | JSON `scan`, `audit`, `image` → PDF download |
| `POST` | `/api/contact` | JSON `name`, `email`, `subject`, `message` → saved to `data/contacts.json` |

Environment variables: `LLM_API_KEY` (enables the AI agent), `LLM_MODEL`, `LLM_BASE_URL` (OpenAI-compatible endpoint), `PORT` (local server).

---

## 👥 Team

### **Sujal K Talreja**
- 🔗 LinkedIn: [Sujal Kishore Kumar Talreja](https://www.linkedin.com/in/sujal-kishore-kumar-talreja-65975b216/)
- 💼 Role: AI/ML Engineer & Full-Stack Developer

### **Yashrajsinh Rathod**
- 🔗 LinkedIn: [Yashrajsinh Rohitsinh Rathod](https://www.linkedin.com/in/yashrajsinh-rohitsinh-rathod-b12124337/)
- 💼 Role: Computer Vision Engineer & Backend Developer

---

## 🏆 Hackathon Achievement

This project was proudly presented at the **Google Cloud Hackathon 2025**, demonstrating innovative use of:
- ☁️ Google Cloud Platform services
- 🤖 YOLOv8 Deep Learning technology
- 🚀 Vercel serverless deployment
- 📊 Real-time data processing
- 🏗️ Smart infrastructure solutions

**Category**: AI for Infrastructure & Smart Cities

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to all functions
- Write unit tests for new features
- Update documentation as needed

---

## 📄 License

This project is developed for educational and competition purposes.

---

## 🙏 Acknowledgments

- Google Cloud Platform for hosting the hackathon
- Ultralytics for the YOLOv8 framework
- Flask for the web framework
- Microsoft for infrastructure AI research
- All open-source contributors

---

## 📞 Support

For questions or issues:
- 📧 Open an issue on GitHub
- 📺 Watch our [YouTube explanation](https://youtu.be/-8m1WSTEQro)
- 🌐 Try the [live demo](https://infrasentinel-henna.vercel.app/)

---

## 🚀 Future Enhancements

- [ ] Multi-model ensemble detection for improved accuracy
- [ ] Real-time video stream processing
- [ ] Mobile application (iOS/Android)
- [ ] RESTful API endpoints for integration
- [ ] Automated reporting system with PDF export
- [ ] Cloud storage integration (Azure Blob, AWS S3)
- [ ] Multi-language support (i18n)
- [ ] Advanced export options (CSV, JSON, XML)
- [ ] Email/SMS alert notifications
- [ ] Integration with IoT sensors
- [ ] 3D visualization of infrastructure
- [ ] Predictive maintenance algorithms

---

## 📈 Performance Metrics

| Metric | Value |
|--------|-------|
| **Inference Speed** | ~50ms per image |
| **Model Size** | 22MB (YOLOv8s) |
| **Supported Image Formats** | JPG, JPEG, PNG |
| **Max Upload Size** | 10MB |
| **Detection Classes** | 5+ infrastructure defect types |
| **Confidence Threshold Range** | 0.1 - 1.0 |
| **Session History** | Last 10 detections |

---

## 🔧 Troubleshooting

### Common Issues

**Issue**: Model not loading
- **Solution**: Ensure `microsoft_infra.pt` exists in `models/` directory

**Issue**: Slow detection
- **Solution**: Reduce image size or increase confidence threshold

**Issue**: No detections found
- **Solution**: Lower confidence threshold or use higher quality images

**Issue**: Upload fails
- **Solution**: Check file size (max 10MB) and format (JPG/PNG)

---

## 🚀 Quick Links

- [Live Demo](https://infrasentinel-henna.vercel.app/)
- [YouTube Demo](https://youtu.be/-8m1WSTEQro)
- [Documentation](#-usage-guide)
- [Architecture](#-architecture-highlights)
- [Team](#-team)

---

<div align="center">

**🛡️ Protecting Infrastructure with Advanced AI Detection**

Made with ❤️ by the InfraSentinel Team

**Version**: 1.0  
**Last Updated**: January 2026  
**Status**: ✅ Production Ready | 🏆 Google Cloud Hackathon 2025

### 🌟 Star this repository if you find it helpful!

</div>
