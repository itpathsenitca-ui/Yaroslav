from distutils.dep_util import newer

import  cv2
from cvzone.HandTrackingModule import HandDetector
hand = HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
cv2.namedWindow("setting")

def noth(x):
    noth(x)
cv2.createTrackbar("s1","setting",0,20,noth)
while True:
    frame = cam.read()[1]
    h,i =hand.findHands(frame)
    p = cv2.getTrackbarPos("s1", "setting")
    print (p)
    if h:
        x = h[0]['lmList'][p][0]
        y = h[0]['lmList'][p][1]
        cv2.circle(frame,(x,y),10,(0,0,0),2)
    cv2.imshow("setting", frame)
    cv2.waitKey(1)
