---
name: privacy-audit
description: Audit Dhvani for privacy and security of microphone audio, transcripts and credentials. Use when adding cloud services, logging, storage, or network features, and before any release.
---

# Privacy and security audit

A always-listening microphone is sensitive; check, with file references:

1. **Always-listening boundary**: audio before wake-word detection stays in memory, is never stored, and is never sent over the network.
2. **Data flow map**: list every place audio or transcripts leave the process (cloud STT/TTS/LLM, telemetry, logs, crash reports). Each must be intentional and documented.
3. **Storage**: any retained recordings/transcripts are opt-in, have a retention limit, and are deletable.
4. **Secrets**: API keys come from env/secret store, not source; `.env` is gitignored.
5. **Command safety**: voice-triggered actions with side effects (smart home, purchases, shell, messages) need confirmation or an allowlist; consider replayed/TTS-injected audio triggering actions.
6. **Network exposure**: no unauthenticated listening ports; local APIs bind to localhost.
7. Report findings by severity with a concrete fix for each.
