import telebot
import os
from dotenv import load_dotenv

# .env faylni yuklaymiz
load_dotenv()

# Bot tokenni olamiz (BOT_TOKEN)
TOKEN = os.getenv("BOT_TOKEN")

# Botni yaratamiz
bot = telebot.TeleBot(TOKEN)

# /start komandasi
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "✅ Salom! Men ishlayapman 🙂\nMenga biror narsa yozing!")

# Oddiy text kelsa (echo)
@bot.message_handler(content_types=["text"])
def handle_text(message):
    bot.send_message(message.chat.id, "📩 Siz yozdingiz: " + message.text)

# Botni ishga tushiramiz
bot.polling(none_stop=True, interval=0)



