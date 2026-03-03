from __future__ import annotations

from dotenv import load_dotenv
load_dotenv() 

import asyncio
from app.db.session import SessionLocal
from sqlalchemy.orm import Session
from app.crud.user import get_users
import os

INTERVAL = int(os.getenv("COACH_INTERVAL", 60))
DEV_USER_ID = os.getenv("COACH_DEV_USER_ID")
DEV_USER_ID = int(DEV_USER_ID) if DEV_USER_ID else None

from app.crud.outbox_message import claim_pending

from telegram import Bot
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN is not set")

bot = Bot(token=TOKEN)

from app.crud.message import create_message
from app.schemas.message import MessageCreate
from datetime import datetime, timedelta, timezone



error_list = ["bot was blocked",
"chat not found",
"can't initiate conversation",
"bot was kicked",
"user is deactivated",
"forbidden"]

async def handle_outbox_item(db: Session, item):
    try:
        MAX_ATTEMPTS = 5
        chat_id = item.user.telegram_chat_id
        if not chat_id:
            raise RuntimeError("telegram_chat_id is not set")

        reply_markup = None
        if item.payload:
            action_type = item.payload.get("type")

            btn_text = "подтверждаешь?"
            if action_type == "task":
                btn_text = "создать задачу"
            elif action_type == "habit":
                btn_text = "создать привычку"
            elif action_type == "deadline":
                btn_text = "создать дедлайн"            
            button = InlineKeyboardButton(text = btn_text, callback_data=f"{action_type}:{item.id}")
            reply_markup = InlineKeyboardMarkup([[button]])

        msg = await bot.send_message(chat_id = chat_id, text = item.text, reply_markup = reply_markup)

        item.status = "sent"
        message_data = MessageCreate(
            user_id=item.user_id,
            role="assistant",
            text=item.text
        )
        create_message(db, message_data, commit=False)
        db.commit()
    except Exception as e:
        item.attempts += 1
        now = datetime.now(timezone.utc)
        err = str(e).lower()

        if any(p in err for p in error_list):
            item.status = "dead"
            item.next_attempt_at = None
            item.user.is_delivery_blocked = True

        elif item.attempts >= MAX_ATTEMPTS:
            item.status = "dead"
            item.next_attempt_at = None

        else:
            item.status = "failed"
            item.next_attempt_at = now + timedelta(seconds=10) * item.attempts
            
        item.last_error = str(e)
        db.commit()

async def delivery_loop():
    while True:
        db = SessionLocal()
        try:
            items = claim_pending(db)
            for item in items:
                await handle_outbox_item(db, item)
        except Exception as e:
            print("delivery_loop error:", e)
        finally:
            db.close()

        await asyncio.sleep(INTERVAL)

def main():
    asyncio.run(delivery_loop())

if __name__ == "__main__":
    main()


