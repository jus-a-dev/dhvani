---
name: release-checklist
description: Pre-release checklist for Dhvani Front Desk. Use when preparing to tag a release, publish the self-hosting guide, or deploy the stack.
---

# Release checklist

Verify and report each item as pass / fail / not applicable; do not tick items you did not check.

- [ ] CI green: lint, unit tests, fixture-based voice pipeline tests.
- [ ] Conversation evaluation scenarios pass against the mocked model, and a recent run against the live model is recorded.
- [ ] Latency p95 not regressed vs the previous release, English and Hindi (`measure-latency`).
- [ ] `privacy-audit` run for this release, with no open high-severity findings.
- [ ] Widget security: per-business keys, allowed origins and rate limits verified on a deployed instance.
- [ ] `docker compose up` works from a clean clone following the self-hosting guide; migrations apply cleanly, including from the previous release's database.
- [ ] Simple_RAG dependency and any STT/TTS models are pinned to specific versions/checksums; model download works from a clean machine.
- [ ] No API keys, audio recordings, transcripts or real business data committed or bundled in images.
- [ ] The widget works on a plain third-party test page in current Chrome, Safari and Firefox, including mobile.
- [ ] CHANGELOG and version updated; rollback plan stated.
