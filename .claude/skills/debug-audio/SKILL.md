---
name: debug-audio
description: Systematically debug Dhvani audio problems: no sound, wake word not triggering or false triggering, bad transcripts, choppy or delayed TTS, device errors. Use when the assistant misbehaves at the audio level.
---

# Debug audio issues

Isolate stage by stage; do not guess.

1. **Reproduce with a file**, not the mic, if possible (see `test-pipeline`). If it only fails live, the problem is capture/device/echo.
2. **Device layer**: list devices (`arecord -l`, `aplay -l`, `pactl list short sources`), confirm the selected device, sample rate and that no other process holds it.
3. **Capture**: record 5 s (`arecord -f S16_LE -r 16000 -c 1 test.wav`) and listen/inspect it. Check clipping, DC offset, level too low, wrong rate (chipmunk/slow audio).
4. **VAD / wake word**: dump scores over time for the failing clip; tune threshold only after confirming input level is sane.
5. **STT**: run the same WAV through the STT engine alone; compare to the expected transcript.
6. **TTS / playback**: synthesize to a file first; if the file is fine the issue is playback buffering or device format.
7. Change one variable at a time, and state the root cause with evidence before fixing.
