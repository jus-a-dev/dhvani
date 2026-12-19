---
name: debug-audio
description: Systematically debug Dhvani voice-session problems: mic not captured in the browser, end-of-speech not detected or cutting off early, bad transcripts, choppy or delayed TTS, WebSocket drops. Use when the voice front desk misbehaves at the audio level.
---

# Debug audio issues

Isolate stage by stage; do not guess.

1. **Reproduce with a file**, not the mic, if possible (see `test-pipeline`). If it only fails live, the problem is in the browser capture or the transport.
2. **Browser capture**: check mic permission, that the page is served over HTTPS (or localhost), the selected input device, and the browser's actual sample rate (often 48 kHz). Check echo cancellation / noise suppression constraints on `getUserMedia`.
3. **Transport**: inspect the WebSocket frames against the documented protocol (Phase 2.3): encoding (PCM vs Opus), sample rate, channels, chunk size, message ordering. Check for disconnects and backpressure on the server.
4. **Server-side audio**: dump the received audio for one session to a WAV (debug flag only, never in production) and listen. Check level, clipping, wrong rate (chipmunk/slow audio), resampling done more than once.
5. **End-of-speech detection**: log speech probabilities over time for the failing clip; tune thresholds/hangover only after confirming input level is sane.
6. **STT**: run the same WAV through the STT provider alone; compare to the expected transcript. Check the language setting (English vs Hindi vs mixed).
7. **TTS / playback**: synthesize to a file first; if the file is fine, the issue is streaming, chunk boundaries or browser playback buffering.
8. Change one variable at a time, and state the root cause with evidence before fixing.
