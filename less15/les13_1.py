import cv2
from cvzone.FaceMeshModule import FaceMeshDetector
camera = cv2.VideoCapture(0)
detector = FaceMeshDetector(maxFaces=100,minDetectionCon=0.8)
v=1
def lookingForAmountFaces(faces,frame):
    global v
    print(f"faces:{len(faces)}" )
    cv2.putText(frame, f"{len(faces)}", (50+v, 50), 1, 1, (255, 255, 0), 3)
    v+=1

for i in range(pow(10,8)):
    frame = camera.read()[1]
    img, faces = detector.findFaceMesh(frame,draw=True)
    print(faces)
    if faces:
        amount = len(faces[0])
        lookingForAmountFaces(faces=faces ,frame=frame)
    cv2.imshow('frame',frame)
    cv2.waitKey(1)
