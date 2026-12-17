---
name: add-intent
description: Add or modify a voice assistant capability (intent/skill such as timer, weather, music, smart home) in Dhvani. Use when the user asks to add, change or remove something the assistant can do.
---

# Add an intent

Before starting, inspect the repo to find how intents are currently registered. If no registry exists yet, propose one (one module per intent, a single registry that maps intent name -> handler) and confirm with the user before building it.

1. Define the intent: name, example utterances (at least 5, varied phrasing), slots/parameters, and the spoken response.
2. Implement the handler as its own module. Handlers must be non-blocking (the pipeline is streaming); long work goes to a background task and the handler returns a short spoken acknowledgement.
3. Register it in the registry; keep intent names unique.
4. Keep spoken responses short and TTS-friendly: no markdown, no URLs, spell out units and numbers where it sounds better.
5. Add tests: utterance -> intent/slot parsing, and handler output. Use the `test-pipeline` skill for end-to-end audio fixtures.
6. Handle failure out loud: what should the assistant say if the API is down or a slot is missing?
