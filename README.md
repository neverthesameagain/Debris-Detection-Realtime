# Real-time Debris Detection System

A real-time web application that detects and classifies debris in images using YOLO (You Only Look Once) object detection model. The application provides a responsive interface for processing images and visualizing detection results with high accuracy and confidence scores.

## 🌟 Key Features

- **Real-time Processing**: Instant debris detection with minimal latency
- **High Accuracy**: Powered by YOLO (You Only Look Once) deep learning model
- **Intuitive Interface**: User-friendly drag-and-drop or file picker for image uploads
- **Interactive Results**: Visual feedback with bounding boxes and confidence scores
- **Responsive Design**: Seamless experience across desktop and mobile devices
- **Dark/Light Mode**: Toggle between themes for comfortable viewing in any lighting condition
- **Detailed Analysis**: Comprehensive detection results with confidence metrics

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Machine Learning**: YOLO (You Only Look Once) model
- **Computer Vision**: OpenCV, PIL (Python Imaging Library)
- **Dependencies**:
  - FastAPI
  - Uvicorn
  - Ultralytics (YOLO)
  - OpenCV
  - Pillow
  - Numpy

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Web browser with JavaScript enabled

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/debris-detection-realtime.git
   cd debris-detection-realtime
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. Start the FastAPI server:
   ```bash
   uvicorn app:app --reload
   ```

2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:8000
   ```

3. Upload an image using the file picker or by dragging and dropping an image onto the designated area.

4. View the detection results, including the processed image with bounding boxes and confidence scores.

## 📁 Project Structure

```
OELP24/
├── app.py                 # FastAPI application
├── index.html             # Frontend interface
├── styles.css             # Styling for the web interface
├── static/                # Directory for storing uploaded and processed images
├── Deb Detection/         # Directory containing YOLO model weights
└── requirements.txt       # Python dependencies
```

## 🔌 API Endpoints

- `POST /predict/`: Accepts an image file and returns detection results
  - Request: Form-data with 'file' field containing the image
  - Response: JSON with detection results and image URL

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [YOLO (You Only Look Once)](https://github.com/ultralytics/yolov5) for state-of-the-art object detection
- [FastAPI](https://fastapi.tiangolo.com/) for the high-performance backend server
- [OpenCV](https://opencv.org/) for image processing
- All other open-source libraries that made this project possible

## 📬 Contact

For any inquiries or feedback, please open an issue on the [GitHub repository](https://github.com/your-username/debris-detection-realtime).
