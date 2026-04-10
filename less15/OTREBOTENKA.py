import random
import  cv2
from cvzone import putTextRect
from cvzone.HandTrackingModule import HandDetector
hand = HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
x1=0
x2=0
y1=0
y2=0
while True:
    frame = cam.read()[1]
    frame = cv2.flip(frame,1)
    h,i =hand.findHands(frame)
    if h:
        for id, i in enumerate (h[0]['lmList'],0):
            (x,y,d) = i
            cv2.circle(frame,(x,y),10,(0,0,255),-1)
            cv2.putText(frame,str(id),(x,y),1,1,(255,0,0),2)
            print(id,i)
    cv2.imshow('setting',frame)
    cv2.imshow('setting',frame)
    cv2.waitKey(1)