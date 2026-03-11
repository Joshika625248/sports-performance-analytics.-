import numpy as np

class ExerciseMetrics:
    def __init__(self, exercise_type="bicep_curl"):
        self.exercise_type = exercise_type
        self.reps = 0
        self.stage = "down" # Stage of the exercise (up or down)
        self.form_score = 100 # Out of 100
        self.feedback = "Good"

    def calculate_angle(self, a, b, c):
        """Calculate the angle between three points."""
        a = np.array([a['x'], a['y']])
        b = np.array([b['x'], b['y']])
        c = np.array([c['x'], c['y']])
        
        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians*180.0/np.pi)
        
        if angle > 180.0:
            angle = 360 - angle
            
        return angle

    def check_posture(self, keypoints):
        """Check for anomalies in posture (e.g., leaning too far forward)."""
        if not all(k in keypoints for k in ['LEFT_SHOULDER', 'LEFT_HIP']):
            return True
            
        shoulder_y = keypoints['LEFT_SHOULDER']['y']
        hip_y = keypoints['LEFT_HIP']['y']
        shoulder_x = keypoints['LEFT_SHOULDER']['x']
        hip_x = keypoints['LEFT_HIP']['x']
        
        # Calculate angle of the torso relative to vertical
        # simple tangent
        if abs(hip_y - shoulder_y) > 0:
            torso_angle = np.abs(np.arctan((shoulder_x - hip_x) / (hip_y - shoulder_y)) * 180 / np.pi)
            if torso_angle > 20: # Leaning more than 20 degrees
                self.feedback = "Keep back straight!"
                self.form_score = max(0, self.form_score - 1)
                return False
        
        self.feedback = "Good Form"
        # Recover form score slowly
        self.form_score = min(100, self.form_score + 0.5)
        return True

    def process_bicep_curl(self, keypoints):
        """Count reps for a bicep curl based on elbow angle."""
        if not all(k in keypoints for k in ['LEFT_SHOULDER', 'LEFT_ELBOW', 'LEFT_WRIST']):
            return
            
        shoulder = keypoints['LEFT_SHOULDER']
        elbow = keypoints['LEFT_ELBOW']
        wrist = keypoints['LEFT_WRIST']
        
        angle = self.calculate_angle(shoulder, elbow, wrist)
        
        # Rep logic
        if angle > 160:
            self.stage = "down"
        if angle < 30 and self.stage == 'down':
            self.stage = "up"
            self.reps += 1
            
        self.check_posture(keypoints)
        
        return {
            "angle": int(angle),
            "reps": self.reps,
            "stage": self.stage,
            "form_score": int(self.form_score),
            "feedback": self.feedback
        }

    def process(self, keypoints):
        if not keypoints:
            return {"reps": self.reps, "form_score": int(self.form_score), "feedback": "No person detected"}
            
        if self.exercise_type == "bicep_curl":
            return self.process_bicep_curl(keypoints)
        else:
            return {"error": "Exercise not supported currently"}
