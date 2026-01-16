import os
from dotenv import load_dotenv
load_dotenv()

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import app.models
from app.db.session import SessionLocal
from app.crud.message import get_messages_by_user, create_message
from app.crud.user import get_user_by_telegram_user_id, create_user_from_telegram, update_telegram_chat_id, get_user
from app.schemas.message import MessageCreate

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


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    db = SessionLocal()
    tg_user_id = update.effective_user.id
    try:
        user = get_user_by_telegram_user_id(db, tg_user_id)
        if user is None:
            return await update.message.reply_text("кем ты ни был, привет, давай знакомится? жми start команду")

        if user and user.is_delivery_blocked:
            user.is_delivery_blocked = False

        user_text = update.message.text
        if user_text:
                message_data = MessageCreate(
                    user_id=user.id, 
                    role="user", 
                    text=user_text
                    )   
                create_message(db, message_data, commit=False)
        else:
            await update.message.reply_text("отправил пустое сообщение? а ты забавный")
        db.commit()
    finally:
        db.close()



def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
