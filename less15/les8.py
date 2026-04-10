import cv2
cam = cv2.VideoCapture(0)
while True:
    frame = cam.read()[1]
    hsv = cv2.flip(frame,1)
    cv2.imshow('flip', hsv)
    cv2.imshow('denis', frame)
    cv2.waitKey(1)
    print(frame)
