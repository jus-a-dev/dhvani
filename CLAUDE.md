# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Dhvani is a voice assistant (Alexa-style audio AI). Git origin: https://github.com/jus-a-dev/dhvani

## Status

Greenfield: the repo contained no code, README or config when this file was written. No build, lint or test commands exist yet. Once a stack is chosen, add the real commands here (including how to run a single test) and remove this section.

## Intended architecture (not yet implemented; update as decisions are made)

A voice assistant is a streaming pipeline, and most changes will touch more than one stage:

wake word → audio capture/VAD → STT → intent/LLM (with tool/skill dispatch) → TTS → audio playback

Decisions still open (record the choice here when made): language/runtime, wake-word engine, STT and TTS engines (local vs cloud), LLM provider, and how "skills" (weather, timers, smart home, etc.) are registered and dispatched.
