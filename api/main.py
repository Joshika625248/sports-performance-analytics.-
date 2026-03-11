from fastapi import FastAPI, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import shutil
import os
import sys

# Add parent directory to path to import core
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.video_processor import VideoProcessor

app = FastAPI(title="Sports Performance Analytics API")

# Setup CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Sports Performance Analytics API"}

@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    """Accepts a video file, processes it, and returns the performance metrics."""
    try:
        # Save the uploaded file temporarily
        file_location = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_location, "wb+") as file_object:
            shutil.copyfileobj(file.file, file_object)

        # Process the video
        processor = VideoProcessor(exercise_type="bicep_curl")
        output_file = f"{UPLOAD_DIR}/annotated_{file.filename}"
        
        # We save an annotated video as well
        metrics = processor.process_video(file_location, output_path=output_file)

        return JSONResponse(content={
            "status": "success",
            "message": "Video processed successfully.",
            "metrics": metrics,
            "processed_video_path": output_file # In a real app we'd return a URL
        })

    except Exception as e:
        return JSONResponse(content={"status": "error", "message": str(e)}, status_code=500)
    finally:
        # Clean up files in a real app (we keep them here for debugging/checking)
        pass
