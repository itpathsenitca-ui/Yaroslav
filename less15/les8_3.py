import  cv2
from cvzone.HandTrackingModule import HandDetector
hand = HandDetector(detectionCon=0.8)
cam = cv2.VideoCapture(0)
while True:
    frame = cam.read()[1]
    h,i =hand.findHands(frame)
    if h:
        print(h[0]['lmList'][0])
    cv2.rectangle(frame, (100, 100), (400, 400), (255, 255, 255), 2)
    cv2.rectangle(frame, (50, 50), (100, 100), (0, 0, 255), 2)
    cv2.rectangle(frame, (700, 700), (900, 900), (255, 0, 255), 2)
    cv2.rectangle(frame, (400,400), (500, 500), (0, 255, 255), 2)
    cv2.rectangle(frame, (100, 100), (400, 400), (255, 255, 255), 2)
    cv2.rectangle(frame, (50, 50), (100, 100), (0, 0, 255), 2)
    cv2.rectangle(frame, (700, 700), (900, 900), (255, 0, 255), 2)
    cv2.rectangle(frame, (400, 400), (500, 500), (0, 255, 255), 2)
    cv2.imshow("my_hand", frame)
    cv2.waitKey(1)
