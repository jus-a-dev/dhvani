---
name: review-audio-change
description: Review a code change to the Dhvani voice pipeline for audio-specific correctness, real-time safety and privacy. Use before merging any change touching capture, VAD, wake word, STT, TTS, playback or intent dispatch.
---

# Review an audio pipeline change

Review the diff (`git diff` or the given PR) against these, in addition to ordinary correctness:

- **Real-time safety**: no blocking I/O, network calls, model loads or large allocations in the audio callback or capture loop. Buffers must not grow unbounded; check queue limits and backpressure.
- **Audio format**: sample rate, channels, bit depth and endianness are consistent across every stage boundary; resampling happens exactly once.
- **Concurrency**: shared state between capture, inference and playback is synchronized; shutdown cancels all tasks and closes streams/devices.
- **Barge-in and echo**: the assistant must not hear and respond to its own TTS output; wake word during playback should interrupt cleanly.
- **State machine**: listening -> processing -> speaking transitions have timeouts and recover from STT/LLM/TTS failure (the assistant says something, never hangs silently).
- **Privacy**: raw audio is not persisted or sent to cloud services unless explicitly intended and documented; nothing is logged that contains transcripts by default.
- **Tests**: new behavior has fixture-based tests (see `test-pipeline`).

Report findings ordered by severity, with file:line references. Say plainly if nothing is wrong.
