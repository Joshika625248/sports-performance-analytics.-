import cv2
import mediapipe as mp
import numpy as np

class PoseEstimator:
    def __init__(self, static_image_mode=False, model_complexity=1, smooth_landmarks=True, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            static_image_mode=static_image_mode,
            model_complexity=model_complexity,
            smooth_landmarks=smooth_landmarks,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )
        # Define important landmarks for exercise tracking
        self.landmarks_mapping = {
            "LEFT_SHOULDER": 11,
            "RIGHT_SHOULDER": 12,
            "LEFT_ELBOW": 13,
            "RIGHT_ELBOW": 14,
            "LEFT_WRIST": 15,
            "RIGHT_WRIST": 16,
            "LEFT_HIP": 23,
            "RIGHT_HIP": 24,
            "LEFT_KNEE": 25,
            "RIGHT_KNEE": 26,
            "LEFT_ANKLE": 27,
            "RIGHT_ANKLE": 28
        }

    def process_frame(self, frame):
        """Processes a single frame and returns the extracted landmarks and annotated frame."""
        # Convert BGR (OpenCV) to RGB (MediaPipe)
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image_rgb.flags.writeable = False
        
        # Perform pose estimation
        results = self.pose.process(image_rgb)
        
        # Convert back to BGR for drawing/display
        image_rgb.flags.writeable = True
        annotated_image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
        
        landmarks = None
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            self.mp_drawing.draw_landmarks(
                annotated_image, results.pose_landmarks, self.mp_pose.POSE_CONNECTIONS,
                self.mp_drawing.DrawingSpec(color=(245,117,66), thickness=2, circle_radius=2),
                self.mp_drawing.DrawingSpec(color=(245,66,230), thickness=2, circle_radius=2)
            )
            
        return landmarks, annotated_image

    def extract_keypoints(self, landmarks, width, height):
        """Extracts X, Y coordinates and visibility for key points."""
        keypoints = {}
        if not landmarks:
            return keypoints

        for name, index in self.landmarks_mapping.items():
            landmark = landmarks[index]
            keypoints[name] = {
                "x": landmark.x * width,
                "y": landmark.y * height,
                "visibility": landmark.visibility
            }
        return keypoints
