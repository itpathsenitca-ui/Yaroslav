from data import idBot,bot, country
import requests

result_msg = ""
for c in country:
    result_msg+=c+"\n"
bot.send_message(idBot,f"Основные страны: {result_msg}")


@bot.message_handler(content_types="text")
def handler_text(msg):
    our_text = msg.text
    url = f"http://universities.hipolabs.com/search?country={our_text}"
    data = requests.request("GET", url)
    print(data)
    all_data = ""
    if data.status_code == 200:
        step1 = data.json()
        for id,elem in enumerate(step1,1):
            all_data+=f"{id}: "+elem['name']+"\n"
        bot.reply_to(msg,all_data )
@bot.message_handler(commands=['start', 'help'])
def handler_start(message):

    bot.reply_to(message, "I am start")
@bot.message_handler(commands=['command'])
def handler_command(message):
    bot.reply_to(message, "I am command")
bot.polling()