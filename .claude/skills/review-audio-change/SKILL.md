---
name: review-audio-change
description: Review a code change to Dhvani's voice session for audio-specific correctness, real-time safety and privacy. Use before merging any change touching browser capture, the voice WebSocket, end-of-speech detection, STT, TTS, streaming playback or barge-in.
---

# Review an audio pipeline change

Review the diff (`git diff` or the given PR) against these, in addition to ordinary correctness:

- **Async safety**: no blocking I/O, sync ORM calls, model loads or CPU-heavy work directly in Channels consumers or the event loop; use `sync_to_async`/worker processes. Queues and buffers must be bounded, with backpressure.
- **Audio format**: sample rate, channels, sample format and encoding are consistent across browser -> WebSocket -> STT and TTS -> browser, and match the documented protocol; resampling happens exactly once.
- **Concurrency and cleanup**: per-session state is not shared across connections; disconnects and timeouts cancel in-flight STT/LLM/TTS tasks and free resources.
- **Barge-in and echo**: the agent must not hear and respond to its own TTS output; a caller speaking during playback stops playback and pending TTS cleanly (Phase 2.5).
- **State machine**: listening -> processing -> speaking transitions have timeouts and recover from STT/LLM/TTS failure out loud; the agent never goes silent.
- **Business scoping**: the session's business is fixed at connect time and used for every retrieval and tool call.
- **Privacy**: raw audio is not persisted or sent anywhere beyond the documented providers unless the business opted in; transcripts are not logged by default.
- **Tests**: new behaviour has fixture-based tests (see `test-pipeline`).

Report findings ordered by severity, with file:line references. Say plainly if nothing is wrong.
