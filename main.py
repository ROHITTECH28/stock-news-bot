import time
from threading import Thread
import feedparser
from flask import Flask
import requests

app = Flask('')


@app.route('/')
def home():
  return 'Bot is Live and Tracking Indian News!'


def run():
  app.run(host='0.0.0.0', port=8080)


def keep_alive():
  t = Thread(target=run)
  t.daemon = True
  t.start()


# ================= Configuration =================
TELEGRAM_BOT_TOKEN = '8679560837:AAEqjdD1qWxewBf0LmC_7Mb__-CqXebsaTw'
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
  print('Fetching news from Google...')
  feed = feedparser.parse(
      RSS_URL,
      request_headers={
          'User-Agent': (
              'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
          )
      },
  )

  print(f'Total entries found: {len(feed.entries)}')

  for entry in feed.entries[:3]:  # Top 3 latest news
    news_id = entry.link
    if news_id not in seen_news:
      seen_news.add(news_id)
      title = entry.title
      link = entry.link

      msg = f'📰 <b>Indian Market News Alert</b>\n\n<b>{title}</b>\n\n🔗 <a href="{link}">Read Full Story</a>'
      send_telegram_msg(msg)


def news_loop():
  send_telegram_msg('🔄 Bot Started! Checking Indian Market News...')
  while True:
    try:
      check_google_news()
    except Exception as e:
      print(f'Error in news loop: {e}')
    time.sleep(120)  # Har 2 minute me check karega


# 1. Flask Web Server Start
keep_alive()

# 2. News Check Loop Start
news_thread = Thread(target=news_loop)
news_thread.daemon = True
news_thread.start()
