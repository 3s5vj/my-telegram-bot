from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# الـ ID الخاص بك كمسؤول
ADMIN_ID = 1431495539
TOKEN = '8820759143:AAGAYDURG4CR6eypCU22isg7356T3JA188Y'

# أمر البداية للجميع
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    # ترحيب خاص ومميز
    await update.message.reply_text(f"أهلاً بك يا {user.first_name} في بوت الخدمات الخاص بنا! 🚀\nأنا هنا للمساعدة، يمكنك اختيار خدماتك من القائمة.")

# لوحة تحكم الأدمن (تظهر لك فقط)
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        keyboard = [['/decor', '/welcome_msg']]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        await update.message.reply_text("أهلاً بك يا أدمن! اختر المهمة:", reply_markup=reply_markup)
    else:
        await update.message.reply_text("عذراً، هذا الأمر مخصص للمسؤول فقط.")

# خدمة الزخرفة
async def decor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أرسل لي الكلام الذي تريد زخرفته الآن!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    # الزخرفة البسيطة للمستخدمين
    decorated = f"✨ {text} ✨"
    await update.message.reply_text(decorated)

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel)) # اكتب /admin في البوت لتظهر لك اللوحة
    app.add_handler(CommandHandler("decor", decor))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    app.run_polling()
    
