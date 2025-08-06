
import telebot

# Replace this with your bot token
API_TOKEN = '8041726152:AAEMnkE0Kr2T2WDHAYNUSLZ9137PUhYqCkI'

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "هلا! أرسل لي مقطع TikTok أو اسأل عن فيلم، مسلسل أو كتاب 🌟")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "هلا 🌟")

bot.infinity_polling()
