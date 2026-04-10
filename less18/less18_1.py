import telebot, cv2
from data import bot, idBot
from cvzone_helper import detector
from cv2_helper import cam, cv2, cvtColor_helper_gray

bot.send_message(idBot, "hello adel")

def compare_text(msg, text):
    if text == "дк+смн=":
        bot.reply_to(msg,"кашенцовы")
    if text == "мзлфф+смн=":
        bot.reply_to(msg,"мазенцовы")
    if text == "дк+мзлфф=":
        bot.reply_to(msg,"камазы")
    if text == "мзлфф+дрейк=":
        bot.reply_to(msg,"мазейки")
@bot.message_handler(content_types=['text'])
def message_handler(msg):
    print (msg.text)
    compare_text(msg, msg.text)
bot.polling()