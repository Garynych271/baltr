import os
from dotenv import load_dotenv
load_dotenv()

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import app.models
from app.db.session import SessionLocal
from app.crud.message import get_messages_by_user
from app.crud.user import get_user_by_telegram_user_id, create_user_from_telegram, update_telegram_chat_id


TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN is not set")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tg_user_id = update.effective_user.id
    tg_chat_id = update.effective_chat.id
    tg_username = update.effective_user.username

    db = SessionLocal()
    try:
        user = get_user_by_telegram_user_id(db, tg_user_id)
        if user is None:
            user = create_user_from_telegram(db, tg_user_id, tg_chat_id, tg_username)
        else:
            update_telegram_chat_id(db, user, tg_chat_id)
    finally:
        db.close()

    await update.message.reply_text(
        "Я балтр, да да. Пока умею только отвечать."
    )

"""
async def get_messаge_for_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    db = SessionLocal()
    try:
        messages = get_messages_by_user(db, 1)
    finally:
        db.close()
    last = messages[-1]
    await update.message.reply_text(last.text)
"""
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    # app.add_handler(CommandHandler("get_messge_for_chat", get_messаge_for_chat))
    app.run_polling()

if __name__ == "__main__":
    main()
