# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Dhvani Front Desk is an open-source AI receptionist for small businesses (clinics, salons, coaching institutes, repair shops). A caller talks or types to a widget embedded on the business's website; the agent answers from that business's own documents, checks availability, books appointments, and takes messages, in English and Hindi. Owners manage everything from a dashboard. Git origin: https://github.com/jus-a-dev/dhvani

The product spec is `docs/whitepaper.md`; the build order is `docs/roadmap.md`. Read the roadmap before starting work: each subphase is one issue and one PR.

It is **not** an Alexa-style always-on device: there is no wake word and no microphone outside an active widget/dashboard session that the caller started.

## Status

Pre-code. No build, lint or test commands exist yet. Phase 0 (roadmap) creates the Django skeleton, Docker Compose and CI; when it lands, add the real commands here (run the stack, run all tests, run a single test, lint) and remove this section.

## Decided stack

Recorded as ADRs under `docs/adr/` (to be written in roadmap Phase 0.2; use the `record-decision` skill).

- Python 3.12, Django 5 + Channels (the voice session is a WebSocket), one codebase.
- Postgres and Qdrant, all run via `docker compose up`.
- Knowledge layer: the `rag` app from https://github.com/jus-a-dev/Simple_RAG, installed as a package (not copied). One business = one `owner` in that app's existing per-owner filtering. Changes to retrieval belong upstream in Simple_RAG.
- LLM: OpenAI-compatible client, Groq by default, swappable for Ollama/vLLM/any compatible endpoint.
- Languages: English and Hindi.
- First channel: web widget + owner dashboard. Phone/WhatsApp are Phase 4 and need a compliance review first.
- Licence: MIT.

Still open: STT and TTS engines (chosen by the Phase 2.1 benchmark, behind swappable provider interfaces).

## Architecture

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
