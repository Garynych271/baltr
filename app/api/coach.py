from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.coach import send_text

router = APIRouter(prefix="/coach", tags=["coach"])

@router.post("/tick/{user_id}")
def tick(user_id: int, db: Session = Depends(get_db)):
    text = send_text(db, user_id)
    return {"text": text}


