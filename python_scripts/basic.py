import cv2
import dlib
import imutils
import time
import winsound
import numpy as np
from scipy.spatial import distance as dist
from imutils import face_utils

# Initialize webcam
cam = cv2.VideoCapture(0)

# Function to calculate Eye Aspect Ratio (EAR)
def calculate_EAR(eye):
    if len(eye) < 6:
        return 1  # If eye landmarks are missing, return high EAR (open eyes)
    y1 = dist.euclidean(eye[1], eye[5])
    y2 = dist.euclidean(eye[2], eye[4])
    x1 = dist.euclidean(eye[0], eye[3])
    EAR = (y1 + y2) / (2.0 * x1)
    return EAR

# Function to calculate Mouth Aspect Ratio (MAR)
def calculate_MAR(mouth):
    y1 = dist.euclidean(mouth[2], mouth[10])  # Vertical distance
    y2 = dist.euclidean(mouth[4], mouth[8])  # Vertical distance
    x1 = dist.euclidean(mouth[0], mouth[6])  # Horizontal distance
    MAR = (y1 + y2) / (2.0 * x1)
    return MAR

# Apply Histogram Equalization to handle brightness changes
def equalize_brightness(gray_frame):
    return cv2.equalizeHist(gray_frame)

# Function to draw landmarks
def draw_face_landmarks(frame, shape):
    for (x, y) in shape:
        cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)
    for (i, j) in face_utils.FACIAL_LANDMARKS_IDXS.values():
        cv2.polylines(frame, [shape[i:j]], isClosed=False, color=(255, 255, 0), thickness=1)

# Constants
default_blink_thresh = 0.25
succ_frame = 20  # Increased to prevent false alarms
count_frame = 0
mar_thresh = 0.6  # Adjusted for better yawning detection

# Load Dlib's models
detector = dlib.get_frontal_face_detector()
landmark_predictor = dlib.shape_predictor('Model/shape_predictor_68_face_landmarks.dat')

# Landmark indices
(L_start, L_end) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(R_start, R_end) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]
(M_start, M_end) = face_utils.FACIAL_LANDMARKS_IDXS["mouth"]

# EAR baseline calibration
baseline_ear = []
calibration_frames = 30

while True:
    ret, frame = cam.read()
    if not ret or frame is None:
        continue
    frame = imutils.resize(frame, width=720)
    img_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    img_gray = np.ascontiguousarray(img_gray, dtype=np.uint8)

    faces = detector(img_gray)
    for face in faces:
        shape = landmark_predictor(img_gray, face)
        shape = face_utils.shape_to_np(shape)
        draw_face_landmarks(frame, shape)

        lefteye = shape[L_start:L_end] if len(shape) > L_end else []
        righteye = shape[R_start:R_end] if len(shape) > R_end else []
        mouth = shape[M_start:M_end]

        left_EAR = calculate_EAR(lefteye)
        right_EAR = calculate_EAR(righteye)
        avg_EAR = (left_EAR + right_EAR) / 2
        mar = calculate_MAR(mouth)

        if len(baseline_ear) < calibration_frames:
            baseline_ear.append(avg_EAR)
            continue

        blink_thresh = max(0.75 * np.mean(baseline_ear), default_blink_thresh)

        if avg_EAR < blink_thresh and mar < mar_thresh:
            count_frame += 1
            if count_frame >= succ_frame:
                cv2.putText(frame, "DROWSINESS ALERT!", (150, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                winsound.Beep(1000, 500)  # Beep only when sustained drowsiness is detected
        else:
            count_frame = 0

        cv2.putText(frame, f"EAR: {avg_EAR:.2f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        cv2.putText(frame, f"MAR: {mar:.2f}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    cv2.imshow("Drowsiness Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
