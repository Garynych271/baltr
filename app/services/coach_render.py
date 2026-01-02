from app.schemas.coach import CoachInput
from datetime import datetime, date


def render_text(ci: CoachInput) -> str:
    message = "привет братольченгоу\n\n"

    message += "у тебе задачи:\n"
    if ci.tasks:
        for task in ci.tasks:
            desc = task.description or "без описания"
            due = f" | до: {task.due_date}" if task.due_date else ""
            message += f"- {task.title} | {desc} | статус: {task.status}{due}\n"
    else:
        message += "- задач нет, а надо бы\n"

    message += "\nу тебе дэдлайны:\n"
    if ci.deadlines:
        for d in ci.deadlines:
            message += f"- {d.title} | статус: {d.status} | до: {d.due_date}\n"
    else:
        message += "- хм... слишком много свободного времени у тебя\n"

    message += "\nу тебе привычки:\n"
    if ci.habits:
        for h in ci.habits:
            message += f"- {h.name} | победная серия: {h.streak}\n"
    else:
        message += "- странный ты, как без привычек-то\n"

    message += "\nну просто пожелаю удачи"
    return message


def render_prompt(ci: CoachInput) -> str:
    prompt = (
        f"Ты тренер по жизни. Стиль: {ci.persona}. Цель: дать сообщение на сегодня. "
        f"Правила: выбери приоритет, будь краток, не выдумывай данных и будь воудешевляющим"
        f"Пользователь: {ci.username}. Сегодня дата: {ci.today}. "
        f"Предпочтительное время сообщений: {ci.preferred_message_time}.\n"
    )
    prompt += "у пользователя задачи:\n"
    if ci.tasks:
        for task in ci.tasks:
            desc = task.description or "без описания"
            due = f" | до: {task.due_date}" if task.due_date else ""
            prompt += f"- {task.title} | {desc} | статус: {task.status}{due}\n"
    else:
        prompt += "задачи не найдены\n"

    prompt += "\nу пользователя дэдлайны:\n"
    if ci.deadlines:
        for d in ci.deadlines:
            prompt += f"- {d.title} | статус: {d.status} | до: {d.due_date}\n"
    else:
        prompt += "дэдлайны не найдены\n"

    prompt += "\nу пользователя привычки:\n"
    if ci.habits:
        for h in ci.habits:
            prompt += f"- {h.name} | победная серия: {h.streak}\n"
    else:
        prompt += "привычки не найдены\n"
    prompt += "Сформируй сообщение на следующие 4 часа: 1 главный фокус + 1–3 шага"
    return prompt

