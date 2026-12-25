import telebot, threading
from flask import Flask

TOKEN = "8984725095:AAGxRN19pb9JuSjo1QYQ6pnVG9eGUgOGPzE"
bot = telebot.TeleBot(TOKEN)
target = {}

@bot.message_handler(commands=['start'])
def start(m):
    parts = m.text.split()
    if len(parts) > 1 and parts[1].isdigit():
        target[m.chat.id] = int(parts[1])
        bot.send_message(m.chat.id, "Ketik pesan anonim lu, nanti gw kirim tanpa nama.")
    else:
        link = f"https://t.me/{bot.get_me().username}?start={m.chat.id}"
        bot.send_message(m.chat.id, f"Link anonim lu:\n{link}\n\nSebar link ini, pesan yang masuk bakal anonim.")

@bot.message_handler(func=lambda m: True)
def kirim(m):
    if m.chat.id in target:
        bot.send_message(target[m.chat.id], f"Pesan anonim baru:\n\n{m.text}")
        bot.send_message(m.chat.id, "Terkirim")
        del target[m.chat.id]
    else:
        bot.send_message(m.chat.id, "Klik /start dulu buat dapet link lu.")

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot online"

threading.Thread(target=lambda: bot.infinity_polling()).start()
app.run(host='0.0.0.0', port=10000)
