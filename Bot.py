import os
import time
import telegram
from telegram.error import TelegramError

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = telegram.Bot(token=TOKEN)

def kirim_sinyal():
    try:
        pesan = (
            "📉 *Sinyal Trading Baru*\n\n"
            "*Pair:* EUR/USD\n"
            "*Arah:* Sell\n"
            "*Entry:* 1.1700\n"
            "*SL:* 1.1730\n"
            "*TP:* 1.1650\n\n"
            "#trading #eurusd"
        )
        bot.send_message(chat_id=CHAT_ID, text=pesan, parse_mode=telegram.ParseMode.MARKDOWN)
        print("✅ Sinyal berhasil dikirim.")
    except TelegramError as e:
        print("❌ Gagal mengirim sinyal:", e)

# Kirim sinyal setiap 1 jam (3600 detik)
while True:
    kirim_sinyal()
    time.sleep(3600)
  python-telegram-bot==13.15
worker: python bot.py
