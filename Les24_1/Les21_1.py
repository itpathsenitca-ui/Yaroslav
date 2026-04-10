import  cv2, cvzone, time, numpy as np
from Grid import createGrid
cam = cv2.VideoCapture(0)
while True:
    frame = cam.read()[1]
    newFrame = createGrid()
    cv2.imshow("new", newFrame)
    cv2.imshow("frame", frame)
    cv2.waitKey(1)