import cv2  # for video rendering
import dlib  # for face and landmark detection
import imutils
from scipy.spatial import distance as dist  # for calculating distance between eye landmarks
from imutils import face_utils  # for extracting facial landmarks

# Capture from webcam instead of video
cam = cv2.VideoCapture(0)

# Function to calculate the Eye Aspect Ratio (EAR)
def calculate_EAR(eye):
    y1 = dist.euclidean(eye[1], eye[5])
    y2 = dist.euclidean(eye[2], eye[4])
    x1 = dist.euclidean(eye[0], eye[3])
    EAR = (y1 + y2) / x1
    return EAR

# Function to draw eye landmarks
def mark_eyeLandmark(img, eyes):
    for eye in eyes:
        pt1, pt2 = (eye[1], eye[5])
        pt3, pt4 = (eye[0], eye[3])
        cv2.line(img, pt1, pt2, (200, 0, 0), 2)
        cv2.line(img, pt3, pt4, (200, 0, 0), 2)
    return img

# Constants
blink_thresh = 0.5
succ_frame = 2
count_frame = 0

# Get landmark indices for left and right eye
(L_start, L_end) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
(R_start, R_end) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]

# Initialize Dlib's face detector and landmark predictor
detector = dlib.get_frontal_face_detector()
landmark_predict = dlib.shape_predictor('Model/shape_predictor_68_face_landmarks.dat')

while True:
    # Read frame from webcam
    ret, frame = cam.read()
    if not ret:
        break  # Exit loop if the camera is not working

    frame = imutils.resize(frame, width=640)
    img_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    import numpy as np
    img_gray = np.ascontiguousarray(img_gray, dtype=np.uint8)

    # Detect faces
    faces = detector(img_gray)
    for face in faces:
        shape = landmark_predict(img_gray, face)
        shape = face_utils.shape_to_np(shape)  # Convert shape object to NumPy array

        # Draw facial landmarks
        for lm in shape:
            cv2.circle(frame, (lm[0], lm[1]), 2, (10, 2, 200), -1)

        # Get left and right eye landmarks
        lefteye = shape[L_start:L_end]
        righteye = shape[R_start:R_end]

        # Calculate EAR
        left_EAR = calculate_EAR(lefteye)
        right_EAR = calculate_EAR(righteye)
        avg = (left_EAR + right_EAR) / 2

        # Draw eye landmarks
        frame = mark_eyeLandmark(frame, [lefteye, righteye])

        # Blink detection logic
        if avg < blink_thresh:
            count_frame += 1
        else:
            if count_frame >= succ_frame:
                cv2.putText(frame, "Face Detected", (30, 30), cv2.FONT_HERSHEY_DUPLEX, 1, (0, 200, 0), 1)
            count_frame = 0

    # Display the frame
    cv2.imshow("Live Face & Eye Detection", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cam.release()
cv2.destroyAllWindows()