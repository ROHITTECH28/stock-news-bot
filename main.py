from flask import Flask
from threading import Thread
import requests
import feedparser
import time

app = Flask('')

@app.route('/')
def home():
    return "Bot is Live and Tracking Indian News!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

keep_alive()

# ================= Configuration =================
TELEGRAM_BOT_TOKEN = "8679560837:AAEqdD7..."  # आपका पूरा बॉट टोकन
TELEGRAM_CHAT_ID = "853391606"

# Google News RSS (Indian Stock Market News)
RSS_URL = "https://news.google.com/rss/search?q=stock+market+india+OR+NSE+OR+BSE&hl=en-IN&gl=IN&ceid=IN:en"

seen_news = set()

def send_telegram_msg(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "HTML"}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Telegram Error: {e}")

def check_google_news():
    feed = feedparser.parse(RSS_URL)
    for entry in feed.entries[:10]: # Top 10 Latest News
        news_id = entry.link
        if news_id not in seen_news:
            seen_news.add(news_id)
            title = entry.title
            link = entry.link
            
            msg = f"📰 <b>Indian Market News Alert</b>\n\n<b>{title}</b>\n\n🔗 <a href='{link}'>Read Full Story</a>"
            send_telegram_msg(msg)

# ================= Main Loop =================
send_telegram_msg("🚀 Google News RSS Feed Activated! Ab koi news nahi chutegi.")

while True:
    try:
        check_google_news()
    except Exception as e:
        print(f"Error in checking news: {e}")
    time.sleep(120) # Har 2 minute me check karega
