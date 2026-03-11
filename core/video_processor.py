import cv2
import json
from .pose_estimation import PoseEstimator
from .metrics import ExerciseMetrics

class VideoProcessor:
    def __init__(self, exercise_type="bicep_curl"):
        self.pose_estimator = PoseEstimator()
        self.metrics = ExerciseMetrics(exercise_type=exercise_type)

    def process_video(self, video_path, output_path=None):
        """Processes an entire video file."""
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            return {"error": "Could not open video."}

        # Get video properties
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        
        out = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

        final_metrics = {}

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Process frame
            annotated_frame, metrics = self.process_frame(frame, width, height)
            final_metrics = metrics # Keep the latest state

            if out:
                out.write(annotated_frame)

        cap.release()
        if out:
            out.release()

        return final_metrics

    def process_frame(self, frame, width=None, height=None):
        """Processes a single frame for real-time streaming."""
        if width is None or height is None:
            height, width, _ = frame.shape

        landmarks, annotated_frame = self.pose_estimator.process_frame(frame)
        keypoints = self.pose_estimator.extract_keypoints(landmarks, width, height)
        
        metrics = self.metrics.process(keypoints)

        # Draw metrics on the frame
        self._draw_overlay(annotated_frame, metrics)

        return annotated_frame, metrics

    def _draw_overlay(self, frame, metrics):
        """Draws the transparent overlay and metrics on the frame."""
        # Draw a semi-transparent rectangle for the dashboard
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (350, 160), (0, 0, 0), -1)
        alpha = 0.5
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
        
        # Add text
        if "error" in metrics:
            cv2.putText(frame, metrics["error"], (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            return

        cv2.putText(frame, f"REPS: {metrics.get('reps', 0)}", (20, 50), cv2.FONT_HERSHEY_DUPLEX, 1, (255, 255, 255), 2)
        cv2.putText(frame, f"STAGE: {metrics.get('stage', 'N/A')}", (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Form score color logic
        score = metrics.get('form_score', 100)
        color = (0, 255, 0) if score > 80 else (0, 165, 255) if score > 50 else (0, 0, 255)
        cv2.putText(frame, f"FORM SCORE: {score}%", (20, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        # Feedback text
        cv2.putText(frame, f"FEEDBACK: {metrics.get('feedback', '')}", (20, 180), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

