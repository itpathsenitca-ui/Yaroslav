import numpy as np, cv2
WIDTH = 640
HIGHT = 480
def createGrid():
    zeroFrame = np.zeros((HIGHT, WIDTH,3),dtype=np.uint8)
    for i in range(0, WIDTH,213):
        for j in range(0,HIGHT, 160):
            cv2.rectangle(zeroFrame, (i, j),(i+WIDTH, j+HIGHT),(0,255,0), 4)
    return zeroFrame