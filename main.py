# ---------------------------
# Telegram Bot with Menu + Q&A + KeepAlive (for Replit)
# ---------------------------

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from flask import Flask
import threading
import os

# 🔑 توکن ربات (از BotFather بگیر و توی Environment Variable بذار: BOT_TOKEN)
TOKEN = os.getenv("BOT_TOKEN")

print("Token is:", TOKEN)

# ---------------------------
# بخش وب‌سرور برای آنلاین موندن
# ---------------------------
app = Flask(__name__)


@app.route('/')
def home():
    return "✅ Bot is alive!"


def run_flask():
    print("🌐 Flask server is running...")
    app.run(host='0.0.0.0', port=8080)

# ---------------------------
# دستورات ربات
# ---------------------------


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["سوال 1", "سوال 2"],
                ["تماس", "راهنما"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "سلام 👋 به ربات پرسش و پاسخ خوش اومدی!\n\n"
        "یکی از گزینه‌ها رو انتخاب کن:",
        reply_markup=reply_markup
    )


async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "سوال 1":
        await update.message.reply_text("✅ جواب سوال 1: این یه پاسخ نمونه است.")
    elif text == "سوال 2":
        await update.message.reply_text("✅ جواب سوال 2: این هم یه پاسخ نمونه است.")
    elif text == "تماس":
        await update.message.reply_text("📞 راه ارتباط با ما: @YourUsername")
    elif text == "راهنما":
        await update.message.reply_text("📖 راهنما: فقط یکی از دکمه‌ها رو انتخاب کن تا جواب رو ببینی.")
    else:
        await update.message.reply_text("🤔 متوجه نشدم! یکی از منوها رو انتخاب کن.")

# ---------------------------
# اجرای همزمان Bot + Flask
# ---------------------------


def run_telegram():
    if not TOKEN:
        print("❌ توکن پیدا نشد! مطمئن شو BOT_TOKEN رو ست کردی.")
        return

    app_bot = Application.builder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

    print("🤖 Telegram Bot is running...")
    app_bot.run_polling()


if __name__ == "__main__":
    t = threading.Thread(target=run_flask)
    t.start()
    run_telegram()
