# Earl voice audition handoff

## Goal

Render the approved Earl caller lines in ElevenLabs using Aaron's Eleven Bells narration as the voice reference. Assemble a brief Wasteland Curiosities exchange with Kit's existing Pocket TTS takes. Keep the result as an audition. Do not add it to the broadcast or the game.

## ElevenLabs connection

The ElevenLabs Codex plugin was installed from the official marketplace with `codex plugin marketplace add elevenlabs/plugin` and `codex plugin add elevenlabs@elevenlabs`. The MCP server is configured at `https://api.us.elevenlabs.io/v1/mcp`. Aaron reported that he approved the browser sign-in. Verify in the new Codex session that ElevenLabs tools are callable and that MCP authentication completed before sending audio or text. The previous session's `codex mcp get elevenlabs` showed the server enabled but did not independently confirm authentication.

## Approved script

Kit: "What did you hear in the house?"

Earl: "Praying. I know how that sounds. I heard it through the wall, plain as day."

Kit: "And what bothered you?"

Earl: "I knew the words."

Aaron explicitly approved this exact short script for an ElevenLabs render on 2026-12-21.

## Voice reference

Use `/home/aaron/animation/thulans-production/episodes/001_eleven_bells/assets/eleven_bells_narration_clean_48k24.wav`. It is Aaron's clean mono narration, 48 kHz PCM 24-bit, 55.829 seconds. SHA-256 `8a4b5ea645afa7557027bb52565be8e53222b4dd0ff81890787da5ffd4780cf5`.

## Existing audition and cleanup note

The first rough exchange is `/home/aaron/Downloads/Last Light - Kit and Earl - Dunwich Audition.mp3`. It combines Earl's original Suno recording from `/home/aaron/Downloads/I Knew The Words.mp3` with existing Kit takes. Aaron said the pacing needs work but Earl's voice sounds alright.

An attempted automated pause and echo cleanup at `/media/aaron/FA601A4A601A0E4F/Games/TTW/tmp/earl-dunwich/earl_reference.wav` mangled the delivery. Aaron rejected it. Do not use that cleaned file. Prefer the Eleven Bells narration reference above for this render.

## Output

Save the ElevenLabs Earl stem and the mixed audition under `/media/aaron/FA601A4A0E4F/Games/TTW/tmp/earl-dunwich/`. Retain the approved text and original voice source. Before finalizing, listen for pacing and confirm the last Earl line lands cleanly after Kit's question.

