import telebot

BOT_TOKEN = "8146872218:AAGFC_kH8D01zX55WUAzLe8obekR7SW8pXU"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Salom! Men ishlayapman 😊"
    )

bot.polling()
