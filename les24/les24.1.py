import cv2, cvzone, time, numpy as np, serial
from cvzone.HandTrackingModule import HandDetector
from Grid import createGrid
from chekFinger import checkArea
detection= HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
uno = serial.Serial("COM3", 9600, timeout=0.1)
prev_cell = 0
while True:
    frame = cam.read()[1]
    hand, img = detection.findHands(frame)
    if hand:
        print(hand) 
        points = hand[0]["lmList"]
        f8 = points[8]
        (x8, y8, d8) = f8
        num = checkArea(x8,y8)
        if num!=0 and num!=prev_cell:
            uno.write(f"{num}".encode("utf-8"))
            prev_cell = num
        print (num)
        cv2.circle(frame, (x8,y8), 10, (255, 0 ,0),-1)
        print(points)
        for id, [x,y, d] in enumerate(points,0):
            cv2.putText(frame, str(id), (x,y),1,2, (0,144,0),3)
    newFrame = createGrid()
    #num = checkArea(200,200)
    #print(num)
    cv2.imshow("new", newFrame)
    cv2.imshow("frame", frame)
    cv2.waitKey(1)