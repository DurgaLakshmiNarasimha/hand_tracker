from hand_tracker import HandTracker
from mouse_controller import MouseController
import cv2

tracker = HandTracker()
mouse = MouseController()

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()
    frame = tracker.process(frame)

    landmarks = tracker.get_landmarks()

    if landmarks:
        mouse.move(landmarks)

    cv2.imshow("Hand Mouse", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break
    