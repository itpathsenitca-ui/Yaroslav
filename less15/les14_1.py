from cvzone.FaceDetectionModule import FaceDetector
from cvzone.HandTrackingModule import HandDetector
import cv2
cam = cv2.VideoCapture(0)
count = 0
hand = HandDetector(detectionCon=0.8)
detector = FaceDetector(minDetectionCon=0.7)
pointHand = 0
# def comparePointHand():
#     def DrawPoints(hands,frame):
#         pointHand > 21
#     global pointHand
#     pointHand += 1
#     for point in hands[0]:
#         if hands:
#             for id in enumerate(hands[0]["Lmlist"],0):
#                 (x,y) = point
#                 if pointHand == id:
#                     cv2.circle(frame,(x,y),5,(0,0,0),-1)
def cvtFrame(frame):
    frame = cv2.flip(frame,1)
    return frame
def cvtHSV(frame):
    res = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    return res
while True:
    frame = cam.read()[0]
    #img,faces = detector.findFaces(frame, draw=True)
    #h,i = hand.findHands(frame)
    # comparePointHand()
    hsv = cvtHSV(frame)
    cv2.imshow('hsv',hsv)
    cv2.imshow("frame",frame)
    cv2.waitKey(1)
    count+=1
    if count > pow(10,9):
        break