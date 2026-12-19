# Dhvani Front Desk — Roadmap

This is the build order for the project described in [`whitepaper.md`](whitepaper.md).
It is split into phases; each phase is a GitHub milestone, and each row below is one
issue and one pull request. Phases 0–3 are filed as issues from the start, so
contributors can pick work without waiting on us. Phase 4 starts as a few open-ended
epics and gets split into concrete issues once Phase 3 ships.

## Decisions already made

- **Licence:** MIT (see the whitepaper for why).
- **First channel:** an embeddable web widget plus an owner dashboard. Phone and
  WhatsApp are planned, not built yet, and show as "Coming soon" in the dashboard.
- **Languages:** English and Hindi for the first release.
- **Knowledge layer:** the `rag` app from
  [Simple_RAG](https://github.com/jus-a-dev/Simple_RAG) (MIT, same author), installed
  as a package rather than copied. Each business maps to one `owner` in that app's
  existing per-owner data filtering.
- **Stack:** Python 3.12, Django 5.2 LTS + Django REST Framework as an API-only backend (no
  server-rendered UI), Channels for the voice WebSocket, Postgres, Qdrant, Docker
  Compose for local and self-hosted deployment. An OpenAI-compatible LLM client (Groq
  by default, swappable for Ollama/vLLM/any compatible endpoint).
- **Frontend:** the owner dashboard and the embeddable widget are built in React
  (plain React or Next.js, decided before Phase 1.6) and talk to the backend only
  through the API. See [ADR 0001](adr/0001-api-only-django-react-frontend.md).

Each of these is recorded as its own ADR under `docs/adr/` as part of Phase 0.

## How we work

- **Labels:** `phase:0` … `phase:4`, `area:agent` / `area:knowledge` / `area:voice` /
  `area:api` / `area:widget` / `area:dashboard` / `area:infra` / `area:docs`, plus `good first
  issue` and `help wanted` for anyone starting out.
- **Issues:** Problem / Proposed fix / Acceptance criteria, with permalinks to the
  relevant code — the same format used in Simple_RAG's issue tracker.
- **Branches and PRs:** one branch and one PR per issue, PR description ends with
  "Closes #n". CI (lint + tests) must be green before merge.
- **Docs travel with code:** a technology choice gets an ADR
  (`docs/adr/NNNN-title.md`); `CLAUDE.md`'s commands section is updated whenever the
  dev setup changes.

## Phase 0 — Foundation

Open-source scaffolding: nothing user-facing yet, but everything a new contributor
needs to get started.

| Subphase | What it delivers |
|---|---|
| 0.1 | `CONTRIBUTING.md` (setup, branch/PR flow), `CODE_OF_CONDUCT.md`, `SECURITY.md` (private reporting for anything touching audio or credentials), issue and PR templates. |
| 0.2 | ADRs for the stack, the licence, the channel order, and the Simple_RAG reuse decision; an architecture overview; `CLAUDE.md` updated to match. |
| 0.3 | **In Simple_RAG:** package the `rag` app so it can be installed by other projects (`pyproject.toml`, install docs, a tagged release). |
| 0.4 | API-only Django project skeleton with Django REST Framework, environment-based settings, a health check API endpoint, and `docker-compose.yml` (api, Postgres). The `rag` app and Qdrant moved to 1.2, since they need 0.3 first. |
| 0.5 | Frontend skeleton: a React app (plain React or Next.js, per its ADR) that calls the health endpoint, with CORS configured on the API and a `frontend` service in Docker Compose. |
| 0.6 | CI (backend and frontend lint + tests on every PR) and a README quick start. |

**Done when:** `docker compose up` serves the health endpoint, the frontend shows its
result, and CI is green.

## Phase 1 — Text front desk (the agent, no voice yet)

| Subphase | What it delivers |
|---|---|
| 1.0 | API foundations: authentication for the dashboard, API versioning, error format, and generated API docs (OpenAPI schema). |
| 1.1 | Owner accounts and a business profile: name, hours, services, tone, greeting. |
| 1.2 | The `rag` app installed from the 0.3 tag and Qdrant added to Docker Compose ([#5](https://github.com/jus-a-dev/dhvani/issues/5)); then knowledge base management: upload and delete documents through the `rag` app, scoped per business; structured FAQ entries. |
| 1.3 | The agent loop itself: prompt built from the business profile, short-term conversation memory, answers only from the business's own knowledge, replies in the caller's language, offers to take a message when it can't answer. |
| 1.4 | A tool registry the agent can call: search the knowledge base, check availability, book an appointment, take a message. |
| 1.5 | Appointments and messages: services, availability rules, booking records, an email notification to the owner. |
| 1.6 | Dashboard (React, using the API): a "Try it" text chat, a conversation log, and an inbox of bookings and messages. |
| 1.7 | A conversation evaluation harness: scripted scenarios for a sample business, with expected tool calls and facts, run in CI against a mocked model and periodically against the live one. |

**Done when:** a sample clinic set up from scratch can answer FAQs and book a correct
appointment over text, and the evaluation scenarios pass.

## Phase 2 — Voice in the dashboard (English, then Hindi)

| Subphase | What it delivers |
|---|---|
| 2.1 | A documented benchmark of speech-to-text and text-to-speech options for English and Hindi — accuracy, latency, and licence — ending in an ADR that names the defaults. |
| 2.2 | Provider interfaces so STT and TTS engines are swappable, with the chosen defaults implemented. |
| 2.3 | A voice session over WebSocket: browser microphone capture, end-of-speech detection, and a documented protocol. |
| 2.4 | Streaming the reply: model output turned into speech sentence by sentence rather than waiting for the whole answer, with per-stage timing. |
| 2.5 | Interrupting the agent while it's talking, and recovering out loud from a failed STT/LLM/TTS call rather than going silent. |
| 2.6 | Hindi end to end, which includes extending Simple_RAG's retrieval to multiple languages. |

**Done when:** an owner can talk to their own front desk in the dashboard, in English
or Hindi, with measured and reported latency.

## Phase 3 — The embeddable widget, and first real users

| Subphase | What it delivers |
|---|---|
| 3.1 | The widget itself: a standalone React bundle loaded by a single script tag, sharing chat and voice components with the dashboard, works on any website, voice and text, accessible, and clear that the caller is talking to an AI. |
| 3.2 | Security for the public-facing widget: per-business keys, allowed origins, and rate limits. |
| 3.3 | A channels page in the dashboard: the widget (live), phone and WhatsApp marked "Coming soon" with a waitlist. |
| 3.4 | A privacy pass: no audio kept by default, retention and deletion controls, a documented data-flow map. |
| 3.5 | Owner insights: which questions the agent couldn't answer, with a one-click path to add them as FAQs. |
| 3.6 | A tagged release with a self-hosting guide and a release checklist. |

**Done when:** a handful of real businesses are running the widget on their own
sites.

## Phase 4 — Beyond the web (future, not yet broken into issues)

- A phone channel, only after a compliance review (the TCPA in the US and TRAI/DPDP
  rules in India both bear on outbound or inbound AI phone calls).
- WhatsApp voice notes.
- Calendar sync and multi-staff scheduling.
- Hosted plans, billing, and multiple users per business.

## Contributing

Pick an open issue labelled `good first issue` or `help wanted` under the relevant
phase milestone, or open a new issue if you see something missing from this plan —
especially around Hindi or other Indic-language speech quality, which is a core goal
of this project, not an afterthought.
