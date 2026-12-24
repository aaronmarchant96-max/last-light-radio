# First visit to the studio

The player can try meeting Kit and Ruby in a small room before the island is built. Each has a greeting and an answer to the same question about playing for a crowd. This is a private test build. The normal playthrough keeps its existing station and saves.

## How to try it

After the running game closes normally, start Mod Organizer with `--profile TTW-LLR-Studio run -e "New Vegas"`. The existing Steam launcher targets another profile. Check the profile name before starting. This profile has an empty local saves directory. From the title screen console use `coc LLRStudioTest`. Quit the test with `qqq`. There is no exit door. Keep normal saves out of this profile.

1. Check that the player lands on the floor facing the desk. Walk up to each host. Check actor height, face color, clothes, collisions and whether the desk blocks conversation.
2. Talk to Kit and Ruby separately. Verify the greeting, subtitle, speaker, voice and the question "Did you two ever play for a crowd?" Kit recalls caravan stops. Ruby tells the hat story. Check that the answer exits dialogue and the other host remains available. Repeat in reverse order.
3. Check for generic spoken lines, missing speech, silent dialogue, unrelated dialogue options and actors leaving their marks. The prototype has no lip files, navigation mesh or travel packages. It uses temporary older appearances. No radio controller, schedule, island access or quest ending is included.

## Build and checks

The [builder](../../fallout-mod/scripts/build_studio.py) uses the installed TTW base records and a pinned YUPTTW 13.9.1 greeting. It appends the lab quest to that dialogue record. This is the only override. Other profiles may have different winning GREETING records. Keep the lab disabled there. A different load order needs a conflict review.

From Games/TTW, with a fresh rebuild directory on Games, run

```sh
s=~/repos/last-light-radio/fallout-mod/scripts
python3 -B "$s/build_studio.py" ../tmp/llr-studio ../tmp/studio-rebuild
python3 -B "$s/check_studio.py" ../tmp/studio-rebuild
python3 -B "$s/check_studio.py" 'mods/Last Light - Studio Lab'
```

The installed copy passed record size, ID, condition, parent group, voice path construction and decoding checks. Local transcription of the four encoded files matched the [lines](../../fallout-mod/scripts/studio/lines.json) allowing punctuation and number formatting. The recordings use the existing Kit and Ruby voice references. The lab has no new station switching code. The active game was left open. Editor inspection and in-game checks remain pending. Neither GECK nor FNVEdit was found in the Games search.

## Community guidance

- [TTW forum on isolated setups and editor cleanup](https://taleoftwowastelands.com/viewtopic.php%40t%3D8120%26start%3D10). Review the plugin in xEdit before wider integration.
- [Archived TTW forum guidelines](https://geckwiki.com/index.php?title=TTW_Mod_Conversion_Package_and_Guidelines) and [navigation workflow](https://geckwiki.com/index.php/Navmesh_Creation_Workflow). Keep original navigation untouched. Build and finalize a new mesh for the room before testing actor travel.
- [GECK dialogue setup](https://geckwiki.com/index.php/Creating_a_new_vendor) and [Nexus forum on voice paths](https://forums.nexusmods.com/topic/9601503-how-can-i-extract-a-specific-voice-line-from-fallout-to-mp3/). Verify the expected filenames and generate lip files in the editor.

## Installed SHA256 checksums

    aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe  LLRStudio.esp
    363572cdf841e5039219a225132914f4a721176317656c6dbff3d550ac4b718b  Sound/Voice/LLRStudio.esp/FemaleOld01/LLRVisit_GREETING_00000806_1.ogg
    9361834c685c995368400332139edefbed8e75abb4b81693f6360470663c4689  Sound/Voice/LLRStudio.esp/FemaleOld01/LLRVisit_LLRStage_00000808_1.ogg
    5845dd2ea391a05e8d4c1f759a0db089c78bb4537776e184599e8ab0730f5710  Sound/Voice/LLRStudio.esp/MaleOld01/LLRVisit_GREETING_00000805_1.ogg
    78df621b66e2195868456585f9b8f0d141e4ebc5d390b262cb488953bd3bab88  Sound/Voice/LLRStudio.esp/MaleOld01/LLRVisit_LLRStage_00000807_1.ogg
