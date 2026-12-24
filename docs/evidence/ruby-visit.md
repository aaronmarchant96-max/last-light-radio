# Ruby's lighthouse visit

Ruby can talk in the Mercer Landing build. Her approved daytime and nighttime greetings are the same takes Aaron already heard. Kit and Ruby also use those same voices when they speak outside the conversation menu. Kit's named .44, Last Call, and Ruby's Road Runner now stay on those same visit records.

## How it works

TTW-LLR-Mercer-Landing loads `LLRRubyVisit.esp` after `LLRKitVisit.esp`. The plugin adds Ruby's greeting and eight conversation topics, then gives Kit and Ruby their own voice types so the vanilla old-person barks no longer play. Nearby hellos and goodbyes reuse the installed greeting and goodbye recordings.

The visit plugin copies the island host records and changes their voice types. Island form IDs are remapped onto Last Light Island's master slot in this plugin. Last Call is `0F00080E`. Road Runner is `0F00080F`. Host packages use the same island master slot. Day lines run from 06:00. Night lines run before 06:00. The island plugin itself is unchanged.

## December 22, 2026 inventory remap

The earlier visit build copied Kit and Ruby without remapping island form IDs. In `LLRRubyVisit.esp`, master index `0E` is `LLRStudio.esp`, so Last Call `0E00080E` resolved to a studio speaker reference instead of the island revolver. The same copy left Road Runner and the host packages on studio local IDs.

The installed visit plugin now remaps those island IDs. Two builds with `PYTHONHASHSEED=0` matched. Relative to the previous visit plugin, only Kit `0F000803` and Ruby `0F000804` changed, and only the Last Call, Road Runner, and package form IDs inside those records. Voice files stayed in place. `build_ruby_visit.py check` and `check_ruby_handoff.py` passed on the installed mod.

- `LLRRubyVisit.esp` SHA256 `ce29438d8e3f805c1912a92215e3c6fa91ca80138037aceab971308c609ed878`
- Previous visit plugin `0c65cce142ad7c4fafe2bba4258e6766b8f470c343f5412ce7ee832c7327059a` is in `Games/TTW/backups/llr-ruby-visit-inventory-20261222/before/`
- `LastLightIsland.esp` stayed `f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c`

In-game inventory still needs a loaded visit after restart. An older save can keep the hosts' previous carried items. Publication stays on hold.

## December 22, 2026 checks

The source set is `Games/TTW/backups/llr-ruby-visit-3/source`. Day and Night match the approved v4 files. The other eight lines are the v2 visit takes. Two builds with `PYTHONHASHSEED=0` matched the plugin and the decoded audio. From the installed Mercer Landing mod directory:

```sh
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_ruby_visit.py check .
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_ruby_handoff.py /media/aaron/FA601A4A601A0E4F/Games/TTW
sha256sum -c ../../backups/llr-ruby-visit-inventory-20261222/SHA256SUMS
```

- `LLRRubyVisit.esp` SHA256 at that install was `0c65cce142ad7c4fafe2bba4258e6766b8f470c343f5412ce7ee832c7327059a`
- `LastLightIsland.esp` at that install was `4d64e90a6e2ab7fe44bec0d0c6a0e81c0d336017a159a6eebafaebb097e587da`
- `LLRKitVisit.esp` stayed `ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608`
- Load order ends `LastLightIsland.esp`, `LLRStudio.esp`, `LLRKitVisit.esp`, `LLRRubyVisit.esp`, `LLRIslandFerry.esp`

faster-whisper tiny.en heard the encoded daytime greeting as "Well, look who made it. I'm Ruby. You hungry?" and the nighttime greeting as "Oh, you can't sleep either? Well, come on in, honey." The Len split heard the first half through "Need a hand, Mama?" and the second half from "Then he'd wait".

In-game conversation, mouth movement, and nearby barks still need a loaded visit. Publication stays on hold.

## Recovery

Restore `profiles/TTW-LLR-Mercer-Landing/plugins.txt` and `loadorder.txt` from `backups/llr-ruby-visit-3/before/`, then remove `LLRRubyVisit.esp`, `sound/Voice/LLRRubyVisit.esp`, and `sound/Voice/LLRKitVisit.esp/LLRKitVoice`. The original Kit files remain in `sound/Voice/LLRKitVisit.esp/MaleOld01`. To undo only the inventory remap, restore `LLRRubyVisit.esp` from `backups/llr-ruby-visit-inventory-20261222/before/`.
