# Visiting Kit Mercer

Kit offers coffee when you visit after midnight. By day he can tell you about the lighthouse, his family, and the music he played with Ruby. His answers are new dialogue drafts.

## How it works

Only TTW-LLR-Studio loads LLRKitVisit.esp after LLRStudio.esp and LastLightIsland.esp. It adds Kit-specific greeting conditions and ten conversation topics. The night greeting runs from midnight until 06:00. Asking about the lighthouse opens the question about Len, then the first broadcast. The change leaves Ruby and generic combat speech alone. Disabling the add-on and loading llrbeforekitvoice restores the previous visit.

Edit fallout-mod/scripts/studio/kit_visit.json. The existing Kit voice prompt and Pocket TTS produced twelve takes. build_kit_visit.py splits them into nineteen mono 24 kHz clips. kit_visit_lips.py uses the local Numen LipGenerator on the corresponding audio and text. Numen does not have to run in the game.

## December 20, 2026 checks

Steam 22380 launches Mod Organizer with --profile TTW-LLR-Studio run -e "New Vegas" via the one-use .next_profile file. The installed mod is Games/TTW/mods/Last Light - Island Test. Games/TTW/backups/llr-kit-visit-1 has the source takes, scripts, previous profile lists, output and checksum manifests.

- LLRKitVisit.esp SHA256 2cffc85314b20ea3cd65091e649a42f8b3f74331e36f5514f32e7a2e5fc7438e
- LIPSUMS SHA256 e730eedfbfdcd561166e28e27c9f12b98d80e69f9a59ad281a42b87f97e91890
- A second build matched the plugin and decoded audio for all nineteen clips. Voice playback, the daytime greeting, the radio joke and the lighthouse, Len and first broadcast sequence worked in game.
- From the installed mod directory run the following checks. The backup uses capital Sound while the live mod uses lowercase sound.

```sh
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_kit_visit.py check .
b=../../backups/llr-kit-visit-1
sed 's@  Sound/@  sound/@' "$b/SHA256SUMS" | sha256sum -c -
sha256sum -c "$b/LIPSUMS"
```

At 01:00 Kit offered coffee. Ten frames showed changing mouth shapes during the greeting. Reloaded the original visit and saved llrkitvoice facing Kit at the original hour.

## Recovery

The last visible message before the freeze said Kit was unconscious. The cause is unknown. The Studio session restarted through Steam 22380 using the same profile override. Loading llrkitvoice restored Kit and the conversation menu. Ruby has a separate llrrubydesign save for ShowRaceMenu.

Both llrkitvoice files matched their backup in Games/TTW/backups/llr-kit-visit-1 using cmp. SHA256 values follow.

- fos 9310ae05d494a83236a487c3049e06d0f731b74d48036a02008f214fc3f47f5a
- nvse bad12af1c301d112a3d8f8e4b4b1d67d6be11f1a9bdefdc909f765077b083784

## In-person voice revision

Kit's first greeting now plays in one piece. His voice has less low-mid buildup and clearer consonants. Only the lighthouse conversation changed.

The first greeting clip had a 0.992 waveform correlation with the captured game audio after alignment at 16 kHz. The original full take carried about -2 dB of relative energy between 160 and 350 Hz and -23 dB between 3200 and 5000 Hz. The revised decoded take measured -4 and -17 dB respectively. Measurements use summed Welch power in each band relative to total power. The relative change is measurable. Listening preference is subjective.

The builder joins Day, Band and Len into single responses. Four longer lines still require two subtitles. For each of the 16 installed clips, kit_visit_lips.py converts the final decoded audio to mono 44.1 kHz for LipGenerator. Check the install with sha256sum -c ../../backups/llr-kit-visit-2/SHA256SUMS from the installed mod directory. The previous session position is saved as llrkitbeforeeq. The original asset folder is preserved in backups/llr-kit-visit-2/original-voice and the previous plugin in backups/llr-kit-visit-1/output.

- LLRKitVisit.esp SHA256 ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608
- SHA256SUMS digest c6517bff66bedf0778b8b6e5211e10968b176ad85c6ec30116b3c2a52507977f
