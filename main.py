import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! Your bot is running successfully.")

def main():
    TOKEN = os.getenv("BOT_TOKEN")
    if not TOKEN:
        print("✖ BOT_TOKEN is not set. Add BOT_TOKEN environment variable.")
        return

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("✅ Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
