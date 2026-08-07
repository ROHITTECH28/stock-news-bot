import feedparser
from flask import Flask
from threading import Thread
import requests
import time

app = Flask('')


@app.route('/')
def home():
  return 'Bot is Live and Tracking Indian News!'


def run():
  app.run(host='0.0.0.0', port=8080)


def keep_alive():
  t = Thread(target=run)
  t.start()


keep_alive()

# ================= Configuration =================
TELEGRAM_BOT_TOKEN = (
    '8679560837:AAEqjdD1qWxewBf0LmC_7Mb__-CqXebsaTw'  # <-- Yahan apna POORA BOT TOKEN daalein
)
TELEGRAM_CHAT_ID = '853391606'

# User-Agent lagaya hai taaki Google block na kare
HEADERS = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    )
}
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
  # Feedparser me user-agent pass kar rahe hain
  feed = feedparser.parse(
      RSS_URL,
      request_headers={
          'User-Agent': (
              'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
          )
      },
  )

  print(f'Total entries found: {len(feed.entries)}')

  for entry in feed.entries[:5]:  # Top 5 news
    news_id = entry.link
    if news_id not in seen_news:
      seen_news.add(news_id)
      title = entry.title
      link = entry.link

      msg = f'📰 <b>Market News Alert</b>\n\n<b>{title}</b>\n\n🔗 <a href="{link}">Read Story</a>'
      send_telegram_msg(msg)


# ================= Main Loop =================
send_telegram_msg('🔄 Bot Restarted! Checking for latest market news...')

while True:
  try:
    check_google_news()
  except Exception as e:
    print(f'Error in news check: {e}')
  time.sleep(120)  # Har 2 minute me check karega
