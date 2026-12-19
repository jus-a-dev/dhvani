---
name: privacy-audit
description: Audit Dhvani Front Desk for privacy and security of caller audio, transcripts, business documents, bookings and credentials. Use when adding cloud services, logging, storage, widget or network features, and before any release.
---

# Privacy and security audit

Check each item with file references:

1. **Microphone boundary**: the mic is only active in a session the caller explicitly started, with a visible indicator, and stops when the session ends. The widget says clearly that the caller is talking to an AI.
2. **Data flow map**: list every place audio, transcripts, documents or personal details leave the process (LLM, cloud STT/TTS, email notifications, telemetry, logs, crash reports). Each must be intentional and documented.
3. **Business isolation**: every query, retrieval call (`rag` owner filter), conversation, booking and message is scoped to one business; look for any path where a business id comes from the client or the model instead of the session.
4. **Storage**: raw audio not stored unless the business opts in; retained audio/transcripts have a retention limit and delete controls; caller personal details are minimised.
5. **Secrets**: API keys come from env/secret store, not source; `.env` is gitignored; per-business widget keys are not secret-bearing on the client.
6. **Public widget**: per-business keys, allowed origins and rate limits are enforced server-side (Phase 3.2); WebSocket connections are authenticated.
7. **Agent safety**: uploaded documents and caller input can contain prompt injection; check the agent cannot be talked into revealing other businesses' data, the system prompt, or performing side-effecting tools without caller confirmation.
8. **Network exposure**: Postgres, Qdrant and admin endpoints are not publicly reachable in the Docker Compose and self-hosting setup.
9. Report findings by severity with a concrete fix for each.
