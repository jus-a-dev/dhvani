---
name: release-checklist
description: Pre-release checklist for Dhvani. Use when preparing to tag, package or deploy a version, especially to a device (e.g. Raspberry Pi or smart speaker).
---

# Release checklist

Verify and report each item as pass / fail / not applicable; do not tick items you did not check.

- [ ] Tests pass, including fixture-based pipeline tests.
- [ ] Latency p95 not regressed vs the previous release (`measure-latency`).
- [ ] Wake word false-accept rate checked on a long silence/TV-noise recording.
- [ ] Models and assets are pinned to specific versions/checksums; model download works from a clean machine.
- [ ] Runs from a clean install following the documented steps (fresh venv/container).
- [ ] Works offline for the features documented as offline.
- [ ] No API keys, audio recordings or transcripts committed or bundled.
- [ ] Service restarts cleanly on crash and on audio-device unplug/replug.
- [ ] CHANGELOG and version updated; rollback plan stated.
