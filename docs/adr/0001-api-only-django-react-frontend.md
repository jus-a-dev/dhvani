# 0001. API-only Django backend, React frontend

**Status:** Accepted (frontend framework, React vs Next.js, still open)
**Date:** 2026-12-19

## Context

Dhvani Front Desk has two user interfaces: the owner dashboard (Phase 1.6) and the embeddable widget that runs on a business's own website (Phase 3.1). The widget has to be a JavaScript bundle loaded from a single script tag on third-party sites, so it can't be a Django-rendered page. The dashboard is a rich app: live chat, voice, a conversation log and an inbox. The roadmap left open whether Django would render the dashboard with its own templates.

## Options considered

1. **Django templates for the dashboard, JS only for the widget.** One deployable and fewer moving parts. But the project would have two UI approaches, the widget and dashboard couldn't share components (chat and voice UI), and the voice UI gets awkward without a component framework.
2. **Django + Django REST Framework as an API only, with all UI in React (plain React or Next.js).** The dashboard and widget share one component library, and the frontend and backend can be developed and tested separately. The costs are a second toolchain (Node), CORS/auth design for a separate origin, and one more service in Docker Compose.
3. **A different backend (e.g. FastAPI).** Rejected: the Simple_RAG `rag` app is a Django app, and reusing it is a core decision.

React and Next.js are both MIT-licensed and free to self-host. Neither affects latency, privacy or Hindi quality on the backend. In the browser, voice capture and playback run on the same web APIs either way.

## Decision

Option 2. The Django backend exposes only:

- a REST API built with Django REST Framework, and
- WebSocket endpoints via Django Channels for the voice session (Phase 2.3), which REST can't carry.

Django renders no UI pages. The Django admin stays available as an internal tool, not a product UI. The owner dashboard and the widget are built in React. Whether to use plain React (e.g. Vite) or Next.js will be decided before Phase 1.6 and recorded as its own ADR. The widget is shipped as a standalone bundle in either case.

## Consequences

- API design and authentication (session/token for the dashboard, per-business keys for the widget) become explicit Phase 1 work, and API endpoints need their own tests.
- The repo will have a frontend app with its own lint, test and build, all run in CI.
- Docker Compose gains a frontend service (or a static build served behind the same proxy).
- Phase 0.4's health check is an API endpoint, not an HTML page.
- CORS and allowed origins must be set up deliberately, which Phase 3.2 needs anyway.
