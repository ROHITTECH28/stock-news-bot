import time
from threading import Thread
import feedparser
from flask import Flask
import requests

app = Flask('')


@app.route('/')
def home():
  return 'Bot is Active and Running!'


def run_flask():
  app.run(host='0.0.0.0', port=8080)


# ================= Configuration =================
part1 = '8679560837:'
part2 = 'AAFcnTv0MmdDWi-_Pz9bN_1N29DB6BTBpw4'
TELEGRAM_BOT_TOKEN = part1 + part2

# Aapki Verified Telegram Chat ID
TELEGRAM_CHAT_ID = '853391606'

# Google News Feed URL
RSS_URL = 'https://news.google.com/rss/search?q=stock+market+india&hl=en-IN&gl=IN&ceid=IN:en'

seen_news = set()


def send_telegram_msg(message):
  url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
  payload = {'chat_id': TELEGRAM_CHAT_ID, 'text': message, 'parse_mode': 'HTML'}
  try:
    res = requests.post(url, json=payload)
    print(f'Telegram Status Code: {res.status_code}')
    print(f'Telegram Response: {res.text}')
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

  # Top 2 latest news
  for entry in feed.entries[:2]:
    news_id = entry.link
    if news_id not in seen_news:
      seen_news.add(news_id)
      title = entry.title
      link = entry.link

      msg = f'📰 <b>Indian Market News Alert</b>\n\n<b>{title}</b>\n\n🔗 <a href="{link}">Read Story</a>'
      send_telegram_msg(msg)


# 1. Flask Web Server Start
flask_thread = Thread(target=run_flask)
flask_thread.daemon = True
flask_thread.start()

# 2. Test Alert (Deploy hote hi sabse pehle ye aayega)
send_telegram_msg('🚀 <b>Bot Live Ho Gaya Hai!</b> Message aa gaya matlab sab sahi hai.')

# 3. Main Loop
while True:
  try:
    check_google_news()
  except Exception as e:
    print(f'Error: {e}')
  time.sleep(60)
