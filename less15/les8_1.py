import  cv2
from cvzone.HandTrackingModule import HandDetector
hand = HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
while True:
    frame = cam.read()[1]
    h,i =hand.findHands(frame)
    cv2.imshow("my_hand", frame)
    cv2.waitKey(1)