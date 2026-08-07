from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot is Live!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

keep_alive()
import finnhub
import requests
import time

# ================= आपकी डिटेल्स =================
TELEGRAM_BOT_TOKEN = "8679560837:AAEqjdD1qWxewBf0LmC_7Mb__-CqXebsaTw"
TELEGRAM_CHAT_ID = "8533919606"
FINNHUB_API_KEY = "D9qdaprndufmdk91m030d9qdaprndufmdk91m03g"
# ==================================================

finnhub_client = finnhub.Client(api_key=FINNHUB_API_KEY)

WATCHLIST = [
    "360ONE", "ABB", "APLAPOLLO", "AUBANK", "ADANIENSOL", "ADANIENT", "ADANIGREEN", 
    "ADANIPORTS", "ADANIPOWER", "ABCAPITAL", "ALKEM", "AMBER", "AMBUJACEM", "ANGELONE", 
    "APOLLOHOSP", "ASHOKLEY", "ASIANPAINT", "ASTRAL", "AUROPHARMA", "DMART", "AXISBANK", 
    "BSE", "BAJAJ-AUTO", "BAJFINANCE", "BAJAJFINSV", "BAJAJHLDNG", "BANDHANBNK", 
    "BANKBARODA", "BANKINDIA", "BDL", "BEL", "BHARATFORG", "BHEL", "BPCL", "BHARTIARTL", 
    "BIOCON", "BLUESTARCO", "BOSCHLTD", "BRITANNIA", "CGPOWER", "CANBK", "CDSL", 
    "CHOLAFIN", "CIPLA", "COALINDIA", "COCHINSHIP", "COFORGE", "COLPAL", "CAMS", "CONCOR", 
    "CROMPTON", "CUMMINSIND", "DLF", "DABUR", "DALBHARAT", "DELHIVERY", "DIVISLAB", 
    "DIXON", "DRREDDY", "ETERNAL", "EICHERMOT", "FORCEMOT", "NYKAA", "FORTIS", "GAIL", 
    "GVT&D", "GMRAIRPORT", "GLENMARK", "GODFRYPHLP", "GODREJCP", "GODREJPROP", "GRASIM", 
    "HCLTECH", "HDFCAMC", "HDFCBANK", "HDFCLIFE", "HAVELLS", "HEROMOTOCO", "HINDALCO", 
    "HAL", "HINDPETRO", "HINDUNILVR", "HINDZINC", "POWERINDIA", "HYUNDAI", "ICICIBANK", 
    "ICICIGI", "ICICIPRULI", "IDFCFIRSTB", "ITC", "INDIANB", "IEX", "IOC", "IRFC", 
    "IREDA", "INDUSTOWER", "INDUSINDBK", "NAUKRI", "INFY", "INOXWIND", "INDIGO", 
    "JINDALSTEL", "JSWENERGY", "JSWSTEEL", "JIOFIN", "JUBLFOOD", "KEI", "KPITTECH", 
    "KALYANKJIL", "KAYNES", "KFINTECH", "KOTAKBANK", "LTF", "LICHSGFIN", "LTM", "LT", 
    "LAURUSLABS", "LICI", "LODHA", "LUPIN", "M&M", "MANAPPURAM", "MANKIND", "MARICO", 
    "MARUTI", "MFSL", "MAXHEALTH", "MAZDOCK", "MOTILALOFS", "MPHASIS", "MCX", 
    "MUTHOOTFIN", "NBCC", "NHPC", "NMDC", "NTPC", "NATIONALUM", "NESTLEIND", "NAM-INDIA", 
    "OBEROIRLTY", "ONGC", "OIL", "PAYTM", "OFSS", "POLICYBZR", "PGEL", "PIIND", 
    "PNBHOUSING", "PAGEIND", "PATANJALI", "PERSISTENT", "PETRONET", "PIDILITIND", 
    "POLYCAB", "PFC", "POWERGRID", "PREMIERENE", "PRESTIGE", "PNB", "RBLBANK", "RECLTD", 
    "RADICO", "RVNL", "RELIANCE", "SBICARD", "SBILIFE", "SHREECEM", "SRF", "MOTHERSON", 
    "SHRIRAMFIN", "SIEMENS", "SOLARINDS", "SONACOMS", "SBIN", "SAIL", "SUNPHARMA", 
    "SUPREMEIND", "SUZLON", "SWIGGY", "TATACONSUM", "TVSMOTOR", "TCS", "TATAELXSI", 
    "TMPV", "TATAPOWER", "TATASTEEL", "TECHM", "FEDERALBNK", "INDHOTEL", "PHOENIXLTD", 
    "TITAN", "TORNTPHARM", "TRENT", "TIINDIA", "UNOMINDA", "UPL", "ULTRACEMCO", 
    "UNIONBANK", "UNITDSPR", "VBL", "VEDL", "VMM", "IDEA", "VOLTAS", "WAAREEENER", 
    "WIPRO", "YESBANK", "ZYDUSLIFE", "PROFIT", "RESULTS", "REVENUE", "DIVIDEND", 
    "BONUS", "BUYBACK", "SPLIT", "RBI", "FED", "INFLATION", "CRUDE", "WAR", 
    "ACQUISITION", "MERGER", "NSE", "NIFTY"
]

seen_news = set()

def send_telegram_alert(headline, summary):
    message = f"🚨 **STOCK & MARKET NEWS ALERT!** 🚨\n\n**{headline}**\n\n📌 {summary[:150]}..."
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    requests.post(url, data=payload)

print("📱 Cloud Server News System Active...")

try:
    send_telegram_alert(" Render Server से बोट कनेक्ट हो गया है! 🚀", "अब आपको 24x7 बिना फोन चालू रखे अलर्ट्स मिलते रहेंगे।")
    print("✅ Connection message sent successfully!")
except Exception as e:
    print("❌ Error:", e)

while True:
    try:
        news = finnhub_client.general_news('general', min_id=0)
        
        for item in news[:10]:
            news_id = item['id']
            headline = item['headline'].upper()
            
            if news_id not in seen_news:
                seen_news.add(news_id)
                
                if any(keyword in headline for keyword in WATCHLIST):
                    print(f"\n[NEW MATCH]: {item['headline']}")
                    send_telegram_alert(item['headline'], item.get('summary', ''))
                    
        time.sleep(3)
    except Exception as e:
        time.sleep(5)
