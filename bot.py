import time
import telegram
import os

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

bot = telegram.Bot(token=TOKEN)

def kirim_sinyal(pesan):
    bot.send_message(chat_id=CHAT_ID, text=pesan)

if __name__ == "__main__":
    while True:
        kirim_sinyal("📢 Sinyal entry EUR/USD terdeteksi di M15.\nEntry SELL dari zona supply.")
        time.sleep(3600)  # Kirim sinyal setiap 1 jam (bisa disesuaikan)
