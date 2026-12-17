---
name: record-decision
description: Record an architecture decision for Dhvani (STT/TTS engine, wake word, LLM provider, local vs cloud, language/runtime) as a short ADR and update CLAUDE.md. Use when a technology choice is made or changed.
---

# Record a decision

1. Create `docs/adr/NNNN-short-title.md` (next number) with: Context, Options considered (with latency, cost, privacy/offline, license), Decision, Consequences.
2. Update the "Intended architecture" / open-decisions section of `CLAUDE.md` so future sessions see the choice. Once a stack exists, also add the real build/run/test commands there.
3. Keep it to one page.
