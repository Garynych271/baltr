from fastapi import FastAPI
from app.api.user import router as user_router
from app.api.user_context import router as user_context_router
from app.api.task import router as task_router
from app.api.message import router as message_router
from app.api.deadline import router as deadline_router
from app.api.habit import router as habit_router
from app.api.coach import router as coach_router

import asyncio
from app.services.coach_loop import coach_loop


app = FastAPI(title="baltr")

app.include_router(user_router, prefix="/users", tags=["users"])

app.include_router(user_context_router, prefix="/context", tags=["context"])

app.include_router(task_router)

app.include_router(message_router)

app.include_router(deadline_router)
app.include_router(habit_router)
app.include_router(coach_router)

@app.get("/")
def read_root():
    return {"status": "okayo"} 


@app.on_event("startup")
async def startup_event():
    print("STARTUP: Creating coach_loop task...", flush=True)
    asyncio.create_task(coach_loop())
    print("STARTUP: Task created!", flush=True)




from sqlalchemy import text
from app.db.session import engine
with engine.connect() as conn:
    print(conn.execute(text("SHOW TIMEZONE")).scalar())
    print(conn.execute(text("SELECT now()")).scalar())


