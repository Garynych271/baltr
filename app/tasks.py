from app.celery_app import celery_app
from dotenv import load_dotenv
load_dotenv() 

from app.db.session import SessionLocal
from app.crud.user import get_users
from app.services.coach import send_text 

@celery_app.task(bind=True, acks_late=True)
def generate_coach_reply(self, user_id):
    db = SessionLocal()
    try:
        users = get_users(db)

        for user in users:
            send_text(db, user.id)

    except Exception as e:
        print("error:", e)
    finally:
        db.close()