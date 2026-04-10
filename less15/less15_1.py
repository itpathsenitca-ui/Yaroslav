import telebot, cv2
import random, os
cam = cv2.VideoCapture(0)
token = "8382089503:AAFG80CTNTaP4IGfELgxglUC8HfDuapZL4A"
idBot = 5546660599
bot = telebot.TeleBot(token=token)
while True:
    frame = cam.read()[1]
    imgs = os.listdir("./img_forgot")
    print(imgs)
    lastIndex = len(imgs)-1
    rand = random.randint(0,1000)
    cv2.imwrite(f"./img_forgot/frame{rand}.jpg", frame)
    bot.send_photo(idBot, open(f"./img_forgot/{imgs[lastIndex]}","rb"), caption="test")
    #bot.send_message(idBot, f"драники-{rand}")
    cv2.waitKey(1000)