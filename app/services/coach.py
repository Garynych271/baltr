from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone

from app.crud.message import get_last_message_by_user

from app.services.coach_input import build_coach_input
from app.services.coach_render import render_text, render_prompt
from app.services.openai_client import llm_generate
from app.crud.outbox_message import has_inflight, create_outbox

def send_text(db: Session, user_id: int):  
    if has_inflight(db, user_id):
        return None
    
    last = get_last_message_by_user(db, user_id)
    if last and last.role == "assistant":
        if (datetime.now(timezone.utc) - last.created_at) < timedelta(hours=4):
            return None
    
    ci = build_coach_input(db, user_id)
    if ci is None:
        print(ci)
        return None
    
    """
    text = render_text(ci)
    """
    prompt = render_prompt(ci)
    
    try:
        text = llm_generate(prompt)
    except Exception as e:
        print("LLM ERROR", repr(e), flush=True)
        text = render_text(ci)
    
    
    return create_outbox(db, user_id, text)

