# Frank's first five calls

Five prepared daytime calls are installed locally. The running station recognized all five. Their performances and game-side triggers still need review in a loaded save.

The [incoming calls](#incoming-calls) supersede the original mixes below.

## What changed

The local director loads a private bank from LastLight/Frank. The five synthetic recordings use the supplied Frank preview and existing Kit and Ruby references with Pocket TTS. Frank's lines have a radio filter. Scripts are in the dialogue directory. No reference audio or generated speech is included in Git.

The separate NVSE load script starts a one-second poll of Fallout3.esm quest 014EA5. A new load token distinguishes listening sessions. The game sends the token, the death and listening flags and the game day in LastLightFrank.txt. The existing four-field clock is unchanged. The game stores the flags on the player using [JIP permanent public variables](https://geckwiki.com/index.php?title=Category%3AAuxiliary-Variable_Functions_%28JIP%29). The player-facing objective and stage assumptions come from the [quest audit](frank-ms18.md).

A valid, current, pre-quest signal and a tuned daytime radio allow calls in ordinary conversation slots. Two other presenter exchanges separate calls. A seven-game-day cooldown applies per clip. A missing or invalid signal excludes Frank. Playback within Frank's designated line for at least 0.75 seconds can produce a receipt for the current load. It cannot prove that a person heard it. Tuning in late can miss this interval. The later host updates, holotape and tribute remain offline prototypes.

## Reproduction and limitations

- Local TTW-Dialectic-QoL profile, Radio Dominion 101.7. Two new text scripts under its NVSE directory mirror fallout-mod/scripts/frank/NVSE. The prior director is retained in Frank/director.before. Applying frank-director.patch to the prior version reproduced the installed script byte for byte.
- From the TTW directory, run python3 -B RadioDominion/LastLight/test_director.py and python3 -B with the repository's fallout-mod/scripts/check_frank_radio.py. The existing suite passed against the staged director and the latter passed against the installed director. The original catalogue contains 149 entries. Runtime registration raised that to 154. Five private MP3s total 622017 bytes. Each passed full decode and silent ffplay output checks. No subjective voice review.
- Start Steam 22380 through the normal TTW-Dialectic-QoL launcher and load a pre-quest save. Check the new heartbeat, call cutoff, heard flag across save reload and both entry routes in [the test plan](frank-ms18.md). These checks are pending. The station service was restarted while idle. The existing game session was left open.
- To revert, stop last-light-radio, restore the prior director, disable only the two new Frank scripts, then restart the service. If the current rotation points at a Frank clip, wait for a regular track before reverting so the previous director recognizes the cue.

## SHA-256 verification

Original director f6f433a19958bd05be1feb1bc9ded1319c40d066ee4b4e8a896336c3e93d959e

Installed files and private recordings in order of A Good Time, Just Me and Steve, A Forecast, Directions and A Postcard

```
a896a18679b5c6e7723169b07439d9d74f6f4bd8b1619e687ef2cd204b130c36  director.py
c2a56ff6262cbd0651a2fa17b225402c252f0bc1a0c7291e1bb4cab05f8dc281  frank_radio.py
5447f354fb56a90e47dd10c5dd8d55bca13d2b9fe7f7cdf8105e691d8c923f12  0.mp3
c0cdc447713b253052f10a76f246378fa570434225497af92194fe496d6f6bea  1.mp3
fb32708a90706cd520a34e53d372cbc2f283f722bbd4332397f25862676df1ee  2.mp3
0c6c1439126fc93d7a94b624cbc97498491f8b9899d8e3207c17a49b751465db  3.mp3
343374f36bd241163fa25fb2d83b73c4d89b56538a403174c653bd662fdebdc8  4.mp3
293ecdb43b2ba599f343c8cffc335e99e80bc7e9614387da6a6b131481f8b676  NVSE/Plugins/scripts/ln_LastLightFrank.txt
2804e26c43af546c8f81911c6c5f11ebff977292293a5106a35836ad19bee4ec  NVSE/user_defined_functions/LastLight/FrankTick.txt
```

## Approved Take J

Aaron selected Take J on 2026-12-16 after playback. It keeps Take H's opening and uses a fresh reading of "Not a long time." No pitch effect was applied. This is a private master for the first call. At approval time the installed bank was unchanged.

From the local LastLight/Frank/approved directory, run `sha256sum -c good-time-take-j.sha256` and `cmp good-time-take-j.wav ../audition/take-j.wav`. Both passed when saved.

```text
02020ee702915d955af05c50855da2cbc28570f4cd3740d9dece91683fae208c  good-time-take-j.wav
```

## Incoming calls

Kit or Ruby introduces each call. A short burst of static opens and closes the connection. The first call includes the entire approved Take J after Ruby and Frank greet each other.

The Beelink rendered 22 new lines from the same private voice references. Frank's new lines use temperature 0.62 and a 220 to 3700 Hz field radio filter. Take J retains its own sound. The Games volume holds the private recipes and listening copy in `tmp/frank-incoming`. Subjective voice matching remains open.

From Games/TTW run the two Python checks above, then check SHA256SUMS inside RadioDominion/LastLight/Frank. The updated receipt test checks each introduction, the minimum listening interval and delivery. A Good Time, Directions and A Postcard use later lines because their first responses are short. Timings in seconds follow the decoded audio.

```text
Call                  Length    Receipt window   Integrated LUFS
A Good Time           16.355    7.625-9.575      -21.8
Just Me and Steve     11.650    5.165-6.685      -22.0
A Forecast            10.550    4.935-6.105      -21.9
Directions            11.890    9.395-11.245     -22.1
A Postcard            11.240    6.665-8.235      -21.7
1b7c19fede790531ac27357f63fc4869b5448fea56f1fa95fd45f8c942094d35  frank_radio.py
708d1681802b94843a2025c1fca62a95cd7445143f0ab3ed29ce24608dfcbf1b  0.mp3
a74cb6e55267931251a76b0e7884a01ecae327587d8258a822759f288c56d183  1.mp3
ddbf32b9ebc2bb05c90e4d57215a6d9bdf0a6389f68da39c88717c890e954153  2.mp3
df72a4c24be25b3bc9e4a64f42ba7d39795aad53ea8fade60a0cfb9f0494da5d  3.mp3
4d84d2f4b382e109dc5d0b84a1d04aa6bf81787f84101131a15337aeb5c0bd00  4.mp3
```

All five files decoded with the expected sample counts. The schedule tests, director checks and simulated receipt checks passed. The restarted service logged 154 blocks. The same live save reported dead=0 and heard=1 before and after restart. This does not verify a fresh receipt.

To roll back just these mixes, stop last-light-radio.service with systemctl --user, restore 0.mp3 through 4.mp3 and SHA256SUMS from Frank/before-incoming-v2 to Frank, restore its frank_radio.py to LastLight, verify the bank hashes and start the service. Preserve rotation.json.

## Song transition check

Three songs appear to have ended early. The station journal shows the next block starting before the scheduled end. It cannot tell us exactly what the listener heard.

The following estimates use the next start time minus the current start time plus the logged starting offset. Journal timestamps have one-second precision. The local journal uses the machine's clock.

```text
2026-12-16  Song                                 Expected   Played   Next
19:48:12    Christmas in the World We Knew        196.20     31.15    A Postcard
22:30:26    Johnny Guitar                         177.57    146.14    Happy Jack's Atomic Diner
22:57:37    Kiss Me Before the Bomb Drops         160.82    116.10    Happy Times
```

All three transitions preceded the call update. Happy Times resumed at 10.60 seconds after the service restart and ran another 151 seconds of its 161.56-second slot. Johnny Guitar also ran a full slot earlier at 21:56:50.

From Games/TTW run the following while the private staging files remain available. The simulation mocks playback and saving.

```bash
python3 -B ../tmp/frank-incoming/audit.py ../tmp/frank-incoming/station.log
python3 -B ../tmp/frank-incoming/jump.py
```

The simulated director retained Kiss Me Before the Bomb Drops for a one-second equivalent clock change and replaced it for seven and sixty seconds. The director treats absolute changes over six seconds after time scaling as waiting or loading unless its fast travel exception applies. Prior logs lack clock deltas, so the cause of each historical transition remains open. No scheduling policy was changed.

The three-minute read-only watch from 23:17:33 to 23:20:33 saw Atomic Sky transition to Leave a Candle in the Window at 23:19:06. No large clock jump or stale signal occurred. See Games/tmp/frank-incoming/watch.log. The monitor has stopped.

## December 19 role check

Automated transcription of the first 13 seconds of each installed Frank call found the former role in 0.mp3 (Kit) and 3.mp3 (Frank). Recheck those two lines against the [revised script](../../fallout-mod/dialogue/frank-long-calls.md) before replacing audio. The other three openings did not use that title. To reproduce, play the opening of each numbered file in Games/TTW/RadioDominion/LastLight/Frank. No installed files changed.
