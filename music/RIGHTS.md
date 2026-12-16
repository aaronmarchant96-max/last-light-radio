# Last Light Radio: Intellectual Property, Music Rights, and Disclosure Policy

Status: `AUTHOR-APPROVED DIRECTION` (2026-12-15)

## 1. Value

Creative work involving original writing, synthesized voices, AI-assisted music, and a fan modification for an existing game requires ironclad rights hygiene. This policy protects Aaron Marchant's ownership of his original work while ensuring third-party recordings, inherited mod files, and unverified generated assets are never bundled illegally or without honest disclosure.

---

## 2. Mechanism

### Author Rights and Licensing (`AUTHOR-APPROVED DIRECTION`)

1. **No Open-Source License**: Last Light Radio carries no open-source license. Aaron Marchant retains all author rights in original characters (Kit, Ruby, and Len Mercer), prose, graphic novel scripts, original lyrics, compositions, and narrative designs, subject to applicable third-party rights.
2. **Third-Party Game Boundaries**: *Fallout* and *Tale of Two Wastelands* names, world elements, and engine formats remain the property of their respective rights holders. The standalone graphic novel (*The Light Never Went Out*) uses zero Fallout intellectual property.

### Redistribution and Bundling Prohibitions (`AUTHOR-APPROVED DIRECTION`)

1. **No Existing Fallout Recordings**: Never bundle licensed commercial music tracks, vanilla game dialogue files, or extracted game audio archives inside this repository or any future mod distribution.
2. **No Unverified Inherited Mod Assets**: Never bundle assets inherited from earlier mods (including historical Radio Dominion materials) without documented permission and redistribution rights verification.
3. **No Uncleared Generated Audio or Voices**: Do not bundle or publish music or voice tracks generated via Suno, Gemini, ElevenLabs, or similar providers until the exact subscription tier at the date of generation, commercial/non-commercial redistribution terms, and voice consent policies are verified and logged against each SHA-256 hash in [`TRACK_MANIFEST.md`](TRACK_MANIFEST.md).

### Mandatory AI Disclosure and Platform Compliance (`AUTHOR-APPROVED DIRECTION`)

1. **Open AI Documentation**: Document all AI assistance (script routing via REI, music synthesis via Suno/Gemini, voice synthesis via ElevenLabs) transparently in manifests and release notes.
2. **Pre-Release Policy Gate**: Before any future public mod upload or graphic novel release, explicitly verify current Nexus Mods AI-content rules, Bethesda modding rules, and active provider terms of service. (This repository initialization does **not** authorize public release.)

### Storage and Security Guardrails (`AUTHOR-APPROVED DIRECTION`)

1. **External Storage First**: Keep uncompressed audio masters, OBS captures, Beelink mix sessions, and large artwork binaries on approved external storage (such as the dedicated Games partition) or quota-checked Git LFS -- never as raw commits in standard Git history.
2. **Permission-Scoped Imports Only**: Agents and scripts may import only files to which they have explicit authorization and verified read access.
3. **Zero Secrets or Raw Game Data**: Never upload `.env` files, API keys, voice cloning tokens, private session logs, save files, or unreviewed game data.

---

## 3. Evidence

Governing rulings and initialization checks enforcing these boundaries live in:

- [`../RULINGS.md`](../RULINGS.md) (Rulings 001, 002, 006)
- [`../.gitignore`](../.gitignore)
- [`TRACK_MANIFEST.md`](TRACK_MANIFEST.md)
- [`../docs/evidence/HANDOFF_2026-12-15_LEDGER.md`](../docs/evidence/HANDOFF_2026-12-15_LEDGER.md)
