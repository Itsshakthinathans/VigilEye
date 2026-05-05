import cv2
import dlib

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ret, frame = cam.read()
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

detector = dlib.get_frontal_face_detector()
faces = detector(gray)

print("Faces:", len(faces))
