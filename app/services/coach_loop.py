from dotenv import load_dotenv
load_dotenv() 

import asyncio
from app.db.session import SessionLocal
from app.crud.user import get_users
from app.services.coach import send_text 
import os

INTERVAL = int(os.getenv("COACH_INTERVAL", 60))
DEV_USER_ID = os.getenv("COACH_DEV_USER_ID")
DEV_USER_ID = int(DEV_USER_ID) if DEV_USER_ID else None

async def coach_loop():
    print("COACH: Loop started!", flush=True)
    while True:
        db = SessionLocal()
        try:
            users = get_users(db)
            print(f"DEBUG: Нашел в базе {len(users)} пользователей", flush=True)
            """
            if DEV_USER_ID is not None:
                users = [u for u in users if u.id == DEV_USER_ID]
            """

            for user in users:
                send_text(db, user.id)

        except Exception as e:
            print("coach_loop error:", e)
        finally:
            db.close()

        await asyncio.sleep(INTERVAL)



            




