---
name: add-tool
description: Add, change or remove a tool the Dhvani Front Desk agent can call (search knowledge base, check availability, book appointment, take message, or a new one). Use when the user asks to change what the receptionist agent can do.
---

# Add an agent tool

Before starting, find the tool registry (roadmap Phase 1.4). If none exists yet, propose one (one module per tool, a single registry mapping tool name -> schema + handler) and confirm with the user before building it.

1. Define the tool: name, a description the LLM will read, a JSON-schema for its arguments, and what it returns. Write at least 5 varied caller requests (English and Hindi) that should trigger it, and a few that should not.
2. Scope everything to the current business: the handler receives the business from the session, never from model-supplied arguments.
3. Implement the handler in its own module. It must be async-safe (it runs inside a Channels consumer during voice sessions); move slow work off the request path and return a short result the agent can speak.
4. Side effects (bookings, messages, notifications) need the caller's explicit confirmation in the conversation before they happen, and must be idempotent against retries.
5. Keep results speakable: no markdown or URLs in anything the agent will read aloud; dates, times and prices in a form TTS pronounces well in both languages.
6. Handle failure out loud: define what the agent says when the tool errors or an argument is missing, and offer to take a message.
7. Add tests: argument validation, handler behaviour, business scoping, and a scenario in the conversation evaluation harness (Phase 1.7) asserting the expected tool call.
