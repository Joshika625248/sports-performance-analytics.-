# AI-Powered Sports Performance Analytics System

A full-stack, AI-powered web application that analyzes athlete movements in real-time. It uses computer vision (OpenCV & MediaPipe) to extract biomechanical keypoints, calculate exercise repetitions, and provide posture feedback.

![Dashboard Preview](https://via.placeholder.com/800x400.png?text=Modern+Analytics+Dashboard)

## Features
- **Accurate Pose Estimation:** Leverages MediaPipe for fast, on-device compatible joint tracking.
- **Biomechanical Metrics:** Extracts joint angles to calculate repetitions (currently optimized for Bicep Curls).
- **Anomaly Detection:** Monitors posture (e.g., leaning) and provides actionable feedback.
- **High-Performance API:** Built with FastAPI for rapid video processing.
- **Modern UI:** A sleek, responsive dashboard built with Tailwind CSS.

## File Structure
```
sports_analytics/
│
├── api/
│   └── main.py              # FastAPI application
├── core/
│   ├── pose_estimation.py   # MediaPipe wrappers
│   ├── metrics.py           # Rep counting and posture algorithms
│   └── video_processor.py   # Complete video pipeline
├── ui/
│   ├── index.html           # Frontend dashboard
│   └── app.js               # Frontend logic and API integration
|
├── requirements.txt
└── README.md
```

## How to Run Locally

### 1. Backend Setup
1. Create a virtual environment (optional but recommended).
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI server:
   ```bash
   cd api
   uvicorn main:app --reload
   ```
   The backend will start running on `http://127.0.0.1:8000`.

### 2. Frontend Setup
Because it uses simple HTML/JS without a build step, you can simply open the `ui/index.html` file in your preferred web browser:
1. Navigate to the `ui/` folder.
2. Double click `index.html` to open it in Chrome/Edge/Firefox.

### 3. Usage
- Ensure the backend is running.
- On the dashboard, upload a short video (MP4) of someone performing a bicep curl.
- The UI will communicate with the backend to process the video, analyze the form, and return the final rep count and form score.
- The annotated video feed is saved in the `api/temp_uploads` folder by default.

## Future Plans
- Add support for real-time webcam streaming via WebRTC/WebSockets.
- Implement more exercise profiles (Squats, Deadlifts).
- Export tracking metrics to CSV/Excel.
