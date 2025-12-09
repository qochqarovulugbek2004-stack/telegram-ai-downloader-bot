import telebot
BOT_TOKEN="BOT_TOKENNI_BU_YERGA_QOYING"
bot=telebot.TeleBot(BOT_TOKEN)
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Salom! Men ishlayapman 😊"
    )
  bot.polling()
