import os
import threading
from flask import Flask
import telebot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)

QUICK_REPLIES = {
    "/s1": "ငါ့အချိန်တွေက ဒီလိုအရာအတွက် တန်ဖိုးမရှိဘူး။",
    "/s2": "နင် ပြောသမျှကို ဂရုစိုက်ပေးမယ်လို့ ထင်နေရင် မှားသွားပြီ။",
    "/bye": "နားထောင်ရတာ အချိန်ကုန်တယ်၊ Bye။",
}

@app.route("/")
def home():
    return "Bot is alive!"

@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    help_text = "Shortcut commands:\n" + "\n".join(
        [f"{cmd} -> {text}" for cmd, text in QUICK_REPLIES.items()]
    )
    bot.reply_to(message, help_text)

@bot.message_handler(func=lambda m: m.text in QUICK_REPLIES)
def handle_quick_reply(message):
    bot.send_message(message.chat.id, QUICK_REPLIES[message.text])

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_bot).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
