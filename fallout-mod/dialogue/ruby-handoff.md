# Ruby Mercer for Agy

Ruby has Aaron's finished appearance. Agy owns her lighthouse conversation. The host is already in the kitchen. Her face, schedule, inventory and Kit's visit should survive the dialogue work.

## The Road Runner

Aaron approved this optional exchange about [Ruby's shotgun](../../docs/evidence/ruby-road-runner.md). It is ready for Agy to implement and voice.

Player: "Why the Road Runner?"

Ruby: "Well, honey, when I pull it out, you best hit the road runnin'."

Ruby chuckles softly after the line. Return to the regular conversation.

## Approved greetings for Agy

Aaron approved the two v4 takes he heard on December 21, 2026. Keep these exact performances, including the final pitch and timing adjustments. No new render is needed.

- Day, `Day_ruby.wav` - "Well, look who made it! I'm Ruby. You hungry?"
- Night, `Night_ruby.wav` - "Oh, you can't sleep either? Well, come on in, honey."

Use [the approved package](file:///home/aaron/Downloads/LLR-Ruby-Greetings-v4.zip) or its verified copy in `Games/TTW/backups/llr-ruby-greetings-v4/approved/`. The parent folder contains different, earlier renders. [Verification details](../../docs/evidence/ruby-greetings-v4.md).

Use the [player writing standard](player-voice.md) for both hosts. The earlier browser prototype is a branching example only.

[Player response draft](ruby-player-responses.md) covers the approved greetings, local replies and family topics. Keep it separate from the current audio install.

## Where to start

Run this from the project root to verify the installed actor, voice type and current conversation plugin.

```sh
python3 -B fallout-mod/scripts/check_ruby_handoff.py /media/aaron/FA601A4A601A0E4F/Games/TTW
```

- Write in [Ruby's existing draft](../scripts/studio/ruby_visit.json). The rows are a stable key, player prompt and host response. Empty prompts are greetings. Only the two v4 greetings below are approved. The [browser experiment](lighthouse-visit.md) is a separate draft. Consult [the family history](../mercers.md) before editing.
- Target LastLightIsland.esp local base 000804 (LLRIslandRuby), placed reference 000825. Use GetIsID on the base. Resolve the master index from the new plugin's masters. The runtime prefix depends on load order. The older LLRStudio.esp stage actor is a different person in the editor.
- Use [Kit's builder](../scripts/build_kit_visit.py) as a reference. It hardcodes Kit's actor, keys, cuts, paths and checks. Suggested separate plugin LLRRubyVisit.esp loads after LLRKitVisit.esp. Carry forward the winning GREETING 000000C8 quest links with master remapping, add Ruby's quest and condition each new response on Ruby. Leave the existing Kit records in their source plugin. Use unique editor IDs and local links.
- Ruby's voice type is FemaleOld01. For the proposed plugin use sound/Voice/LLRRubyVisit.esp/FemaleOld01/ with paired OGG and LIP files using the editor's response names. Use Ruby's existing clean voice reference for approved takes. Derive animation from each final clip as in [Kit's lip builder](../scripts/kit_visit_lips.py). Confirm each part moves in game.
- Test both hosts on either side of 06:00, including goodbye, a second visit and reload. The live Mercer Landing install is [Ruby's lighthouse visit](../../docs/evidence/ruby-visit.md). Keep llrrubyfinal as the authoring save.

[Verified files and recovery](../../docs/evidence/ruby-face.md)

## Handoff to Codex (2026-12-21)

### Installed State (Unchanged)
- `TTW-LLR-Studio`, `mods/Last Light - Island Test/`, `profiles/TTW-LLR-Studio/{plugins,loadorder}.txt`, `LLRKitVisit.esp`, and all saves (`llrpreruby`, `llrrubyfinal`) remain **untouched**.
- `check_ruby_handoff.py` passed (`Ruby base 0E000804 placed 0E000825 FemaleOld01. Kit GREETING 000000C8 present.`).
- Disk headroom: `/` `12G` free, Games `/media/aaron/FA601A4A601A0E4F` `6.8G` free.

### Completed & Staged Off-Line
- **Ruling 075 logged** in [RULINGS.md](../../RULINGS.md#ruling-075---last-light-island-skiff-transportation): two-stage skiff travel (`LLRIslandFerry.esp`, Point Lookout only initially -> unlocks DC `DLC04RiverboatLanding` `0x06000E13` once `LLRMetMercers = 1`, `DLC04FadeToandFromBlackISFX` + 60-minute lapse). Open choice from Aaron: static moored skiff at each unlocked dock vs. disable/enable traveling-skiff swap.
- **Builders written & verified:**
  - [build_ruby_visit.py](../scripts/build_ruby_visit.py) (`SHA256 25d2ee9f886d2e47b4a8d0c192dc29e18c95fd89e865e55338e3f2c7af3c0ca1`) - builds standalone `LLRRubyVisit.esp` loading after `LLRKitVisit.esp`, explicitly remaps winning `GREETING 000000C8` `QSTI` links (preserving `LLRStudio.esp` + `KitVisit 0x10000800` and adding `RubyVisit 0x11000800`), conditions all Ruby lines via `GetIsID(0x0F000804)`, splits `Len` cleanly into 2 subtitles (`<= 149` B each). `build_ruby_visit.py check` passed on `v1` (`11` voice files, `8` topics).
  - [ruby_visit_lips.py](../scripts/ruby_visit_lips.py) (`SHA256 3309d9e86b4fee6d3c4e2430317ede2a05473491ebe4d4fda2a3ef9ba6d4488a`) - mirrors `kit_visit_lips.py` for Numen `LipGenerator.exe`.
- **Voice takes & pitch-stability fix (Beelink `potatoking@192.168.1.85`):**
  - `v1` (`backups/llr-ruby-visit-1/`, Beelink `~/Games/RadioDominion/Glasses/rubyvisit21/`) used `Glasses/ruby.wav` (`IQR 82.4 Hz`, 100 Hz swing in first 3s), causing `207-298 Hz` drift across lines. Aaron rejected `v1` for unstable pitch.
  - `v2` (`backups/llr-ruby-visit-2/`, Beelink `~/Games/RadioDominion/Glasses/rubyvisit21_v2/`, audition `~/Downloads/LLR-Ruby-Visit-v2.mp3` `SHA256 df7df36a94f5685894be1b346245290aa5bd0c3c84072b566cc2b5db9cd38aed`) switched prompt to `booth20b/04_oneradio_08_ruby.wav` (`221.2 Hz` median, `23.4 Hz` IQR), split long lines into short sentence chunks, ran 4 seeds/chunk at `temp 0.32-0.36` with F0 scoring around `220 Hz`, and tightened spread to **`220-246 Hz` (`26 Hz`)**. Also `Len_break` updated to `[4.4, 4.48]` in `backups/llr-ruby-visit-2/metrics.json` (needs updating in `build_ruby_visit.py` alongside neutral EQ `highpass=f=80,lowpass=f=9500,alimiter=limit=0.88:level=0:latency=1` once takes are locked).

### Mercer Landing install (2026-12-22)

The v2 visit set was staged with only Day and Night replaced by the approved v4 files. `ruby_visit.json` now uses those greeting lines. The Len split follows the v2 pause at 4.30-4.57 seconds. Approved greetings were encoded without the conversation EQ. Remaining visit lines kept the existing close-conversation EQ. Lips were generated from the final game audio. `LLRRubyVisit.esp` is installed in `Last Light - Mercer Landing` after `LLRKitVisit.esp`. Kit and Ruby now use `LLRKitVoice` and `LLRRubyVoice`, and nearby hello and goodbye lines reuse the conversation recordings. In-game listening is still open. See [Ruby's lighthouse visit](../../docs/evidence/ruby-visit.md).
