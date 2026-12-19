---
name: test-pipeline
description: Test Dhvani's voice pipeline (end-of-speech detection, STT, agent, TTS, WebSocket session) using recorded audio fixtures instead of a live microphone. Use when verifying or debugging any voice change, or adding audio test cases.
---

# Test the pipeline with fixtures

Never rely on a live mic for verification; it is not reproducible.

1. Fixtures live in `tests/fixtures/audio/` as 16 kHz mono 16-bit WAV, each with a sibling `.json` holding the language, expected transcript, and expected agent behaviour (tool call and/or key facts in the reply). Check the repo for the actual convention first and follow it if it differs. Fixtures must be synthetic or recorded with consent, never real caller audio.
2. Cover English, Hindi and code-mixed (Hinglish) speech; clean and noisy audio; silence-only (must not produce a turn); pauses mid-sentence (must not cut off early); fast speech; interruptions during agent playback (barge-in).
3. Test stages in isolation (WAV -> end-of-speech, WAV -> STT, text -> agent with a mocked LLM, text -> TTS) before the full chain, so failures localize. Agent behaviour itself is covered by the text conversation evaluation harness (roadmap Phase 1.7); voice tests only need to show the voice layer feeds it correctly.
4. For STT, assert on word error rate under a threshold, not exact string equality; set thresholds per language.
5. For the full session, drive the WebSocket consumer with Channels' test communicator, streaming the fixture in realistic chunk sizes.
6. Convert new recordings with: `ffmpeg -i in.m4a -ar 16000 -ac 1 -sample_fmt s16 out.wav`
7. Run the project's test command (find it in CLAUDE.md) and report failures with the stage that failed.
