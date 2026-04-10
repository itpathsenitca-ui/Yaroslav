import  cv2
from cvzone.HandTrackingModule import HandDetector
hand = HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
size = 128
color_white = (255,255,255)
thinklans = 3
while True:
    frame = cam.read()[1]
    h,i =hand.findHands(frame)
    cv2.rectangle(frame, ( 128 * 1, 0), (2*128,  size), color_white , thinklans)
    cv2.rectangle(frame, (2*128, 0), (3*128, size), color_white ,thinklans)
    cv2.rectangle(frame, (3*128, 0), (4*128, size),color_white ,thinklans)
    cv2.rectangle(frame, (4*128, 0), (5*128, size), color_white ,thinklans)
    cv2.imshow("my_hand", frame)
    cv2.waitKey(1)
