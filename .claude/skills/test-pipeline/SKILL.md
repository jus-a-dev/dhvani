---
name: test-pipeline
description: Test the Dhvani voice pipeline (wake word, VAD, STT, intent, TTS) using recorded audio fixtures instead of a live microphone. Use when verifying or debugging any pipeline change, or adding audio test cases.
---

# Test the pipeline with fixtures

Never rely on a live mic for verification; it is not reproducible.

1. Fixtures live in `tests/fixtures/audio/` as 16 kHz mono 16-bit WAV, each with a sibling `.json` holding the expected transcript and intent. Check the repo for the actual convention first and follow it if it differs.
2. Cover: clean speech, background noise, silence-only (must not trigger), near-miss wake words (must not trigger), and accented/fast speech.
3. Test stages in isolation (feed WAV -> STT, text -> intent, text -> TTS) before the full chain, so failures localize.
4. For STT, assert on word error rate under a threshold, not exact string equality.
5. For wake word and VAD, track both false accepts and false rejects.
6. Convert new recordings with: `ffmpeg -i in.m4a -ar 16000 -ac 1 -sample_fmt s16 out.wav`
7. Run the project's test command (find it in CLAUDE.md or the repo config) and report failures with the stage that failed.
