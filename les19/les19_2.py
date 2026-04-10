from data import bot, idBot
from les19_1 import getTokenFromBinance, getAllDataFromBinance
bot.send_message(idBot, "кашенцовы")
@bot.message_handler(content_types="text")
def getTokenPriceFromBinance(msg):
    text = msg.text
    print(msg)
    resp = getTokenFromBinance(text)
    bot.reply_to(msg, str(resp))
bot.polling()