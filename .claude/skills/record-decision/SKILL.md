---
name: record-decision
description: Record an architecture decision for Dhvani Front Desk (stack, licence, channel order, Simple_RAG reuse, STT/TTS engine, LLM provider, storage, hosting) as a short ADR and update CLAUDE.md. Use when a technology choice is made or changed.
---

# Record a decision

1. Create `docs/adr/NNNN-short-title.md` (next number, starting at 0001) with: Status, Context, Options considered (with latency, cost, privacy/self-hostability, licence, and English/Hindi quality where relevant), Decision, Consequences. If it replaces an earlier ADR, mark the old one "Superseded by NNNN".
2. Update the "Decided stack" section of `CLAUDE.md` (and remove the item from "Still open") so future sessions see the choice. If the dev setup changed, also update the commands there.
3. If the decision changes the plan, update `docs/roadmap.md` too.
4. Keep it to one page.
