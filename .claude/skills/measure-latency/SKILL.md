---
name: measure-latency
description: Measure and reduce end-to-end response latency in the Dhvani voice pipeline. Use when the assistant feels slow, or after changing STT, LLM, TTS or audio buffering.
---

# Measure latency

Perceived latency = time from end of user speech to first audible response. Target: under ~1.5 s.

1. Instrument per-stage timestamps: end-of-speech detected, STT final, intent/LLM first token, TTS first audio chunk, playback start. Add them if missing, behind a debug flag.
2. Run the same fixture set at least 10 times and report p50 and p95 per stage, not single runs. Use the `test-pipeline` fixtures.
3. Identify the dominant stage before optimizing anything.
4. Usual levers: shorter VAD end-of-speech hangover, streaming STT partials, streaming LLM tokens into TTS sentence by sentence, smaller/quantized models, keeping models warm, caching static responses.
5. Report a before/after table. Do not claim an improvement without numbers.
