from sqlalchemy.orm import Session
from datetime import date

from app.crud.user import get_user
from app.crud.user_context import get_context
from app.crud.task import get_tasks_by_user
from app.crud.deadline import get_deadlines_by_user
from app.crud.habit import get_habits_by_user
from app.crud.message import get_messages_by_user

from app.schemas.coach import CoachInput, CoachTask, CoachDeadline, CoachHabit, CoachMessage


def build_coach_input(db: Session, user_id: int) -> CoachInput | None:
    user = get_user(db, user_id)
    if not user:
        return None

    ctx = get_context(db, user_id)
    tasks = get_tasks_by_user(db, user_id)
    deadlines = get_deadlines_by_user(db, user_id)
    habits = get_habits_by_user(db, user_id)
    messages = get_messages_by_user(db, user_id)

    today = date.today()

    tasks_filtered = [
        t for t in tasks
        if t.status != "done"
    ]
    tasks_filtered.sort(key=lambda t: (t.due_date is None, t.due_date))

    deadlines_filtered = [
        d for d in deadlines
        if d.status == "active"
    ]
    deadlines_filtered.sort(key=lambda d: d.due_date)

    tasks_filtered = tasks_filtered[:5]
    deadlines_filtered = deadlines_filtered[:5]

    messages.reverse()

    return CoachInput(
        user_id=user.id,
        username=user.username,
        persona=ctx.persona if ctx else "mentor",
        preferred_message_time=ctx.preferred_message_time if ctx else "evening",
        today=today,

        tasks=[CoachTask.model_validate(t) for t in tasks_filtered],
        deadlines=[CoachDeadline.model_validate(d) for d in deadlines_filtered],
        habits=[CoachHabit.model_validate(h) for h in habits],
        messages=[CoachMessage.model_validate(m) for m in messages],
    )
