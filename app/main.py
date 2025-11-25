from fastapi import FastAPI
from app.api.user import router as user_router
from app.api.user_context import router as user_context_router
from app.api.task import router as task_router
from app.api.message import router as message_router
from app.api.deadline import router as deadline_router


app = FastAPI(title="baltr")

app.include_router(user_router, prefix="/users", tags=["users"])

app.include_router(user_context_router, prefix="/context", tags=["context"])

app.include_router(task_router)

app.include_router(message_router)

app.include_router(deadline_router)

for r in app.routes:
    if "messages" in r.path:
        print(r.path, r.methods)

@app.get("/")
def read_root():
    return {"status": "okayo"}


