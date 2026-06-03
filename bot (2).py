import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

# ============================
# توکن خودت رو اینجا بذار
BOT_TOKEN = "8949321501:AAHbD9ke2N7rWZFH9r0ApyH_YmktKYCTdeA"
# ============================

COINS = {
    "بیتکوین": "bitcoin", "bitcoin": "bitcoin", "btc": "bitcoin",
    "اتریوم": "ethereum", "ethereum": "ethereum", "eth": "ethereum",
    "تتر": "tether", "tether": "tether", "usdt": "tether",
    "بایننس": "binancecoin", "bnb": "binancecoin",
    "سولانا": "solana", "solana": "solana", "sol": "solana",
    "ریپل": "ripple", "xrp": "ripple",
    "دوج": "dogecoin", "dogecoin": "dogecoin", "doge": "dogecoin",
    "ترون": "tron", "tron": "tron", "trx": "tron",
}

def get_price(coin_id):
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=usd,irr"
        r = requests.get(url, timeout=10)
        data = r.json()
        usd = data[coin_id]["usd"]
        irr = data[coin_id]["irr"] // 10
        return f"💰 قیمت:\n🌍 دلار: ${usd:,.2f}\n🇮🇷 تومان: {irr:,.0f} تومان"
    except:
        return "❌ خطا در دریافت قیمت. دوباره امتحان کن."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! 👋\nاسم ارز دیجیتال رو بنویس:\n\n"
        "• بیتکوین\n• اتریوم\n• سولانا\n• دوج\n• BTC، ETH ..."
    )

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()
    if text in COINS:
        await update.message.reply_text(get_price(COINS[text]))
    else:
        await update.message.reply_text("❓ این ارز رو نمیشناسم!\n\nبنویس: بیتکوین، اتریوم، سولانا، دوج...")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, price))

print("ربات روشن شد...")
app.run_polling()
