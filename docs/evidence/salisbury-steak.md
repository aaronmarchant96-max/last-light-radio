# Salisbury Steak playback check

Kit introduces the full commercial. Ruby gets the first word after the vinyl fades. [Read the script](../../radio/daytime/salisbury-steak.md).

## Assembly

The Beelink rendered Kit and Ruby using their existing voices. The original download is unchanged. The private Games/tmp/salisbury directory holds render.py, build.py and the preview. The station uses a mono copy at 44100 Hz. The commercial starts at 12.330 seconds and Ruby starts at 95.893. The slot lasts 109.743 seconds at -16.8 integrated LUFS. A separate 1.040-second synthetic chuckle overlaps the next song. Its input was "Heh, heh." The preview uses four seconds of Big Iron. Live rotation selects the next song normally.

## Checks

From Games/TTW run these commands. The [patch](../../fallout-mod/scripts/salisbury.patch) applies to the versions backed up under RadioDominion/LastLight/Salisbury/original. Keep the ad registered if rotation.json names it as the current block.

```sh
python3 -B RadioDominion/LastLight/test_director.py
python3 -B ~/repos/last-light-radio/fallout-mod/scripts/check_frank_radio.py
(cd RadioDominion/LastLight/Salisbury && sha256sum -c SHA256SUMS)
journalctl --user -u last-light-radio.service -n 10
```

The staged director passed rotation, continuous handoff, clock jump, tune-away and silent player tests. The installed service registered 155 blocks on December 17. Frank's regression checks passed. In-game listening and the naturalness of the synthetic chuckle remain unverified.

```text
4c344ce4cd84733731e15e247705f69eb4cbb4e2a6483a166310ad3e56071995  Salisbury Steak Commercial.mp3
e2049e776521700272ba080f2193a54e8ad68126d2612b86d3c750465ee84518  chuckle.wav
d2b0482b7dc357234eeb32259119d41c2d4a92a7ab4a2f89180b9c5fec0c7ed5  spot.wav
b7fe44daa0e7eb1467b5588f348bbcbc270ad7beceeaa74b4d806e966e929475  director.py
9372c691758961eb636e84bd5488c71ddf1ddd538ff05499e6d832922a230268  test_director.py
```
