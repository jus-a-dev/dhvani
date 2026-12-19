# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Dhvani Front Desk is an open-source AI receptionist for small businesses (clinics, salons, coaching institutes, repair shops). A caller talks or types to a widget embedded on the business's website; the agent answers from that business's own documents, checks availability, books appointments, and takes messages, in English and Hindi. Owners manage everything from a dashboard. Git origin: https://github.com/jus-a-dev/dhvani

The product spec is `docs/whitepaper.md`; the build order is `docs/roadmap.md`. Read the roadmap before starting work: each subphase is one issue and one PR.

It is **not** an Alexa-style always-on device: there is no wake word and no microphone outside an active widget/dashboard session that the caller started.

## Commands

Backend only so far; the frontend app has not been created (add its commands here when it is). Needs Docker Engine 25+ and Compose 2.20+ (the api healthcheck uses `start_interval`). Setup: `cp .env.example .env`, then set `SECRET_KEY` and `POSTGRES_PASSWORD` (the file shows how to generate them).

```sh
docker compose up -d --build --wait     # Postgres + API at http://127.0.0.1:8000 (migrates on start; --wait returns once the health check passes)
docker compose logs -f api               # API logs ("time LEVEL logger: message"; LOG_LEVEL in .env)
curl http://127.0.0.1:8000/api/v1/health/

# From backend/ (uv manages Python 3.12 and the venv; tests need the compose db running)
uv sync                                  # install deps
uv run pytest                            # all tests
uv run pytest tests/test_health.py::test_only_allows_get   # one test
uv run ruff check . && uv run ruff format --check .        # lint + format check (CI runs both)
uv run python manage.py makemigrations   # after model changes; CI fails on missing migrations
uv add <pkg>   /   uv add --dev <pkg>    # add a dependency (commit uv.lock)
```

Compose publishes Postgres on host port 5433 (`POSTGRES_PORT`), not 5432, so it doesn't collide with a local Postgres; `POSTGRES_HOST`/`POSTGRES_PORT` in `.env` point there. Inside compose the API reaches it as `db:5432`.

`POSTGRES_PASSWORD` is stored in the `pgdata` volume on first start; changing it in `.env` later has no effect and the API fails with "password authentication failed". To change it: `docker compose down -v` (deletes the local database), then `up` again.

## Code layout

- `backend/config/`: settings (everything from env vars via django-environ; the database from separate `POSTGRES_*` variables, never a URL), root URLs. All API routes live under `/api/v1/`.
- `backend/accounts/`: custom `User` model (`AUTH_USER_MODEL`). Extend this; never switch back to `auth.User`.
- `backend/core/`: cross-cutting endpoints (health check).
- `backend/tests/`: pytest-django tests, run against Postgres (CI uses a Postgres service).
- CI (`.github/workflows/ci.yml`): `backend` job (lint, format, migrations, tests) and `compose` job (builds the image, starts the stack from `.env.example`, checks the health endpoint). Actions are pinned to commit SHAs; Dependabot updates them and `uv.lock`.
- Logging: one console format for everything (`LOGGING` in settings). Never log driver error messages, credentials or caller content at INFO or above.
- DRF defaults (`REST_FRAMEWORK` in settings): JSON only, `IsAuthenticated` everywhere, session auth only. A public endpoint must set `permission_classes` explicitly.

## Decided stack

Recorded as ADRs under `docs/adr/` (the rest are written in roadmap Phase 0.2; use the `record-decision` skill).

- Backend: Python 3.12, Django 5.2 LTS + Django REST Framework, **API only** (no Django templates or server-rendered UI pages; the Django admin is internal only). Django Channels serves the voice session WebSocket. See `docs/adr/0001-api-only-django-react-frontend.md`; versions and tools (uv, ruff, pytest, django-environ, psycopg 3, Postgres 17) in `docs/adr/0002-backend-tooling.md`.
- Frontend: the owner dashboard and the embeddable widget are built in React and talk to the backend only via the REST API and the voice WebSocket. The widget ships as a standalone bundle loaded by one script tag.
- Postgres and Qdrant, all run via `docker compose up` (Qdrant is added with the `rag` app in Phase 1.2).
- Knowledge layer: the `rag` app from https://github.com/jus-a-dev/Simple_RAG, installed as a package (not copied). One business = one `owner` in that app's existing per-owner filtering. Changes to retrieval belong upstream in Simple_RAG.
- LLM: OpenAI-compatible client, Groq by default, swappable for Ollama/vLLM/any compatible endpoint.
- Languages: English and Hindi.
- First channel: web widget + owner dashboard. Phone/WhatsApp are Phase 4 and need a compliance review first.
- Licence: MIT.

Still open:
- Plain React (e.g. Vite) vs Next.js for the frontend, to be decided before roadmap Phase 1.6 and recorded as an ADR.
- STT and TTS engines (chosen by the Phase 2.1 benchmark, behind swappable provider interfaces).

## Architecture

Frontend (React dashboard + widget) → REST API (DRF) / voice WebSocket (Channels) → Django backend.

Text path (Phase 1): caller message → agent loop (prompt from business profile + short-term memory) → tool calls (search knowledge base, check availability, book appointment, take message) → reply.

Voice path (Phase 2) wraps the same agent: browser mic → WebSocket → end-of-speech detection → STT → agent → reply streamed to TTS sentence by sentence → playback, with barge-in and spoken recovery from STT/LLM/TTS failures.

Cross-cutting rules:
- Every query, document and record is scoped to one business; nothing may leak across businesses.
- The agent answers only from the business's own knowledge and offers to take a message otherwise.
- Raw audio is not stored unless the business opts in (with retention limits and deletion).

## Conventions

- One branch and one PR per issue; PR description ends with "Closes #n"; CI must be green.
- A technology choice gets an ADR (`docs/adr/NNNN-title.md`).
- Update this file's commands whenever the dev setup changes.
