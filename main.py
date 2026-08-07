import time
from threading import Thread
import feedparser
from flask import Flask
import requests

app = Flask('')


@app.route('/')
def home():
  return 'Bot is Live and Tracking Indian News!'


def run_flask():
  # Flask server silently background me chalega
  app.run(host='0.0.0.0', port=8080)


# ================= Configuration =================
TELEGRAM_BOT_TOKEN = '8679560837:AAEqdD1qWxewBf0LmC_7Mb__-CqXebsaTw'
TELEGRAM_CHAT_ID = '853391606'

RSS_URL = 'https://news.google.com/rss/search?q=stock+market+india&hl=en-IN&gl=IN&ceid=IN:en'
seen_news = set()


def send_telegram_msg(message):
  url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
  payload = {'chat_id': TELEGRAM_CHAT_ID, 'text': message, 'parse_mode': 'HTML'}
  try:
    res = requests.post(url, json=payload)
    print(f'Telegram Send Status: {res.status_code}')
  except Exception as e:
    print(f'Telegram Error: {e}')


def check_google_news():
  print('Checking Google News RSS...')
  feed = feedparser.parse(
      RSS_URL,
      request_headers={
          'User-Agent': (
              'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
          )
      },
  )

  print(f'Total news found: {len(feed.entries)}')

  # Top 3 latest news
  for entry in feed.entries[:3]:
    news_id = entry.link
    if news_id not in seen_news:
      seen_news.add(news_id)
      title = entry.title
      link = entry.link

      msg = f'📰 <b>Indian Market News Alert</b>\n\n<b>{title}</b>\n\n🔗 <a href="{link}">Read Story</a>'
      send_telegram_msg(msg)


# 1. Flask ko Background Thread me chalu karein
flask_thread = Thread(target=run_flask)
flask_thread.daemon = True
flask_thread.start()

# 2. Telegram par Startup Message bhejein
send_telegram_msg('🚀 Bot Started Successfully! Tracking Market News...')

# 3. Main Loop (Yeh script ko Render par kabhi band nahi hone dega)
while True:
  try:
    check_google_news()
  except Exception as e:
    print(f'Error: {e}')
  time.sleep(120)  # Har 2 minute me check karega
