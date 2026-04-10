
    frame = cam.read()[1]import telebot, cv2
import random, os, cvzone
from cvzone.FaceMeshModule import FaceMeshDetector
detector = FaceMeshDetector(maxFaces=15)
cam = cv2.VideoCapture(0)
token = "8382089503:AAFG80CTNTaP4IGfELgxglUC8HfDuapZL4A"
idBot = 5546660599
bot = telebot.TeleBot(token=token)
while True:
    img, faces = detector.findFaceMesh(frame)
    imgs = os.listdir("./img_forgot")
    print(imgs)
    lastIndex = len(imgs)-1
    rand = random.randint(0,1000)
    cv2.imwrite(f"./img_forgot/frame{rand}.jpg", frame)
    bot.send_photo(idBot, open(f"./img_forgot/{imgs[lastIndex]}","rb"), caption="test")
    cv2.imshow("frame", frame)
    #bot.send_message(idBot, f"драники-{rand}")
    cv2.waitKey(1000)