---
name: measure-latency
description: Measure and reduce end-to-end response latency in Dhvani's voice and text front desk. Use when the agent feels slow, or after changing STT, retrieval, LLM, TTS or audio streaming.
---

# Measure latency

Perceived latency = time from the end of the caller's speech (or message send) to the first audible (or visible) response. Target for voice: under ~1.5 s.

1. Instrument per-stage timestamps (roadmap Phase 2.4): end-of-speech detected, STT final, retrieval done, LLM first token, first sentence complete, TTS first audio chunk, first chunk sent to the browser. Add them if missing, behind a debug flag; never log transcript content with them.
2. Run the same fixture set at least 10 times and report p50 and p95 per stage, not single runs. Use the `test-pipeline` fixtures. Measure English and Hindi separately.
3. Identify the dominant stage before optimizing anything.
4. Usual levers: shorter end-of-speech hangover, streaming STT partials, starting retrieval on partial transcripts, skipping retrieval when no tool/knowledge is needed, streaming LLM tokens into TTS sentence by sentence, smaller or quantized models, keeping models warm, caching the greeting and other fixed phrases.
5. Report a before/after table. Do not claim an improvement without numbers.
