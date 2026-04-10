from data import bot, idBot
bot.send_message(idBot,"You can choice any commands, for example /start or /command")
@bot.message_handler(commands=['start','начать'])
def handler_start(msg):
    bot.reply_to(msg, "Добро пожаловать! Вы нажали кнопку старт")
@bot.message_handler(commands=['commands'])
def handler_command(msg):
    for i in range(0, 10):
        bot.reply_to(msg, f"Вы нажали команды! {i}")
bot.polling()