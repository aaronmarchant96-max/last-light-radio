# Frank's first five calls

Five prepared daytime calls are installed locally. The running station recognized all five. Their performances and game-side triggers still need review in a loaded save.

## What changed

The local director loads a private bank from LastLight/Frank. The five synthetic recordings use the supplied Frank preview and existing Kit and Ruby references with Pocket TTS. Frank's lines have a radio filter. Scripts are in the dialogue directory. No reference audio or generated speech is included in Git.

The separate NVSE load script starts a one-second poll of Fallout3.esm quest 014EA5. A new load token distinguishes listening sessions. The game sends the token, the death and listening flags and the game day in LastLightFrank.txt. The existing four-field clock is unchanged. The game stores the flags on the player using [JIP permanent public variables](https://geckwiki.com/index.php?title=Category%3AAuxiliary-Variable_Functions_%28JIP%29). The player-facing objective and stage assumptions come from the [quest audit](frank-ms18.md).

A valid, current, pre-quest signal and a tuned daytime radio allow calls in ordinary conversation slots. Two other presenter exchanges separate calls. A seven-game-day cooldown applies per clip. A missing or invalid signal excludes Frank. Playback within Frank's first line for at least 0.75 seconds can produce a receipt for the current load. It cannot prove that a person heard it. Tuning in late can miss this interval. The later host updates, holotape and tribute remain offline prototypes.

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
