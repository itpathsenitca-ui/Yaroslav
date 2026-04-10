from cvzone.HandTrackingModule import HandDetector
import csv, cv2, time
detection = HandDetector(detectionCon=0.8, maxHands=10)
cam = cv2.VideoCapture(0)
with open("hands.csv","w") as f:
    writer = csv.writer(f)
    writer.writerow(["times","Amount of hands"])
    while True:
        frame = cam.read()[1]
        frame = cv2.flip(frame,1)
        handsDetection, img = detection.findHands(frame)
        if handsDetection:
            amountOfHands = len(handsDetection)
            writer.writerow([time.time(),amountOfHands])
        cv2.imshow('frame',frame)
        cv2.waitKey(1)
