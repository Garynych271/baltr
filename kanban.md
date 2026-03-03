# Kanban — Baltr

## Backlog
-  [ ] решить проблему с токеном(засвеченый. в чатах, в логировании(важно ли?))
-  [ ] ускорить реактивный режим
-  [ ] блокировка пользователя(чат удалён/бот заблокирован/кикнут)
## Doing


## Review

## Done
- [ ] Lease timeout (processing recovery)
- [ ] Probe / blocked (delivery_blocked)
- [ ] Backoff (next_attempt_at)
- [ ] Feature: Reactive Memory (Inbound persistence)
    - [ ] Update `handle_message`: save user text to `messages` table.
    - [ ] Logic: ensure `is_delivery_blocked` is cleared on any user input.
    - [ ] Context: update `build_coach_input` to include short-term history (last 10 msgs).
    - [ ] Prompt: update LLM rendering to support conversation history format.
- [ ] Logic: Split Proactive/Reactive triggers in coach loop
    - [ ] If last message is 'user' -> respond immediately.
    - [ ] If last message is 'assistant' -> wait 4h before nudging.
- [ ] Feature: AI Agency (Write access)
    - [ ] Prompt Engineering: Добавить в render_prompt инструкцию по разметке намерений (создание задач/привычек).
    - [ ] Intent Parser: Реализовать логику поиска JSON или тегов в ответе LLM внутри handle_message.
    - [ ] Interactive Delivery: Добавить в OutboxMessage поддержку кнопок (чтобы доставщик знал, что к тексту нужно прикрепить InlineKeyboardMarkup).
    - [ ] Callback Handler: Создать обработчик нажатия кнопки, который вызывает те самые «холостые» круды (например, create_task).
    - [ ] Feedback Loop: Сделать так, чтобы после нажатия кнопки Балтр присылал подтверждение: «Записал, легенда!».
    - [ ] attempts >= MAX_ATTEMPTS перевод в dead даже если не пермоментная ошибка
    