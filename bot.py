from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# التوكن الخاص بك
TOKEN = '8820759143:AAGAYDURG4CR6eypCU22isg7356T3JA188Y'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("مرحباً بك! البوت يعمل بنجاح.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # هنا سيقوم البوت بإعادة إرسال ما ترسل له كاختبار
    await update.message.reply_text(f"استلمت رسالتك: {update.message.text}")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), echo))
    app.run_polling()
  
