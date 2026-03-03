import os
from dotenv import load_dotenv
load_dotenv()

import logging
from telegram.ext import Application, ContextTypes

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters, CallbackQueryHandler
import app.models
from app.db.session import SessionLocal

from app.crud.message import get_messages_by_user, create_message
from app.crud.user import get_user_by_telegram_user_id, create_user_from_telegram, update_telegram_chat_id, get_user
from app.crud.task import create_task, get_task
from app.crud.deadline import create_deadline
from app.crud.habit import create_habit
from app.crud.outbox_message import get_outbox_item

from app.schemas.message import MessageCreate
from app.schemas.task import TaskCreate
from app.schemas.habit import HabitCreate
from app.schemas.deadline import DeadlineCreate

from app.tasks import *

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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
        generate_coach_reply.delay(user.id)
        db.commit()
    finally:
        db.close()

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    db = SessionLocal()
    tg_user_id = update.effective_user.id
    user = get_user_by_telegram_user_id(db, tg_user_id)
    try:
        query = update.callback_query
        callback_data = query.data.split(":")
        if callback_data[0] == "task":
            outbox_item = callback_data[1]
            item = get_outbox_item(db, outbox_item)
            if not item or not item.payload:
                await query.answer("Уже обработано")
                await query.edit_message_text(text="готово")
                return
            task = item.payload
            task_data = TaskCreate(
                user_id=user.id,
                title=task.get("title"),
                description=task.get("description"),
                due_date=task.get("due_date"),
                status=task.get("status")
            )
            item.payload = None
            create_task(db, task_data)
            await query.answer("Задача добавлена!")
            await query.edit_message_text(text=f" Задача '{task_data.title}' создана.")

        elif callback_data[0] == "habit":
            outbox_id = callback_data[1]
            item = get_outbox_item(db, outbox_id)
            
            if not item or not item.payload:
                await query.answer("Уже создано")
                await query.edit_message_text(text="Привычка уже в списке.")
                return

            payload = item.payload
            habit_data = HabitCreate(
                user_id=user.id,
                name=payload.get("name") or payload.get("title"),
                frequency=payload.get("frequency", "daily")
            )
            item.payload = None
            create_habit(db, habit_data)
            
            await query.answer("Привычка добавлена!")
            await query.edit_message_text(text=f"привычка '{habit_data.name}' создана")
        elif callback_data[0] == "deadline":
            outbox_id = callback_data[1]
            item = get_outbox_item(db, outbox_id)
            
            if not item or not item.payload:
                await query.answer("Уже создано")
                await query.edit_message_text(text="временной пакт активирован")
                return

            payload = item.payload
            deadline_data = DeadlineCreate(
                user_id=user.id,
                title=payload.get("title"),
                due_date=payload.get("due_date"),
                status=payload.get("status", "active")
            )
            item.payload = None
            create_deadline(db, deadline_data)

            await query.answer("время закапало, спеши")
            await query.edit_message_text(text=f"дедлайн '{deadline_data.title}' добавлен.")
    except Exception as e:
        db.rollback()
        print(e)
    finally:
        db.close()


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    err = context.error
    logger.exception("Unhandled %s: %s", type(err).__name__, err, exc_info=err)


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_error_handler(error_handler)
    print("bot started") 
    logger.info("Starting bot polling...")
    app.run_polling(drop_pending_updates=True) 
    
if __name__ == "__main__":
    main()
