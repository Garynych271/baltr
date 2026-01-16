# Kanban — Baltr

## Backlog

## Doing
- [ ] Feature: Reactive Memory (Inbound persistence)
    - [ ] Update `handle_message`: save user text to `messages` table.
    - [ ] Logic: ensure `is_delivery_blocked` is cleared on any user input.
    - [ ] Context: update `build_coach_input` to include short-term history (last 10 msgs).
    - [ ] Prompt: update LLM rendering to support conversation history format.

## Review

## Done
- [ ] Lease timeout (processing recovery)
- [ ] Probe / blocked (delivery_blocked)
- [ ] Backoff (next_attempt_at)

