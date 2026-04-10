from data import bot, idBot, types

@bot.message_handler(commands=["start"])
def hender_start(msg):
    keybord = types.InlineKeyboardMarkup(row_width=3)
    btn1 = types.InlineKeyboardButton(text="Belarusi", callback_data="Belarusi")
    btn2 = types.InlineKeyboardButton(text="Belaruskj", callback_data="Belaruskj")
    btn3 = types.InlineKeyboardButton(text="Belarushfd", callback_data="Belarusfd")
    keybord.add (btn1, btn2, btn3)
    bot.send_message(idBot, "Show btn", reply_markup=keybord)
bot.polling()