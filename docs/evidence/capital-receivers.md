# Last Light around the Capital

Three rooms have their own short broadcasts. Each set plays one conversation and its full song on repeat. The sets have no power switch or live synchronization.

## Test setup

December 20 recheck. TTW-LastLight-Test enables the mod folder, but LastLightCapital.esp is absent from plugins.txt. Treat these sets as inactive. The following procedure applies only when the plugin is active. After closing the game normally, launch Mod Organizer with `--profile TTW-LastLight-Test run -e "New Vegas"`. Confirm LastLightCapital.esp is still checked. In a disposable session visit RCHangarDeckMid, MerestiMetro02 and OurLadyHope01. Check the speaker distance, repeat boundary, absence of competing GNR and nearby quest behavior. These checks remain open. Disable just this mod to restore the three radios before starting the test session.

## Checks on 2026-12-17

From Games/TTW run `python3 -B ~/repos/last-light-radio/fallout-mod/scripts/build_capital_sets.py ../tmp/sets-rebuild` into a new folder. Games/tmp/llr-sets holds audit.py, check.py, output and prior profile lists. The audit compared active interior references and cell records. Rivet City's 060403AA uses the TTW override including ownership. Meresti 0602E905 and the hospital 060A8605 retain their original transforms. The replacement objects use the local vintage radio model. The new sound sources use the listener scene template. The installed files matched output. Group sizes, 28 records including groups after the header, three emitter positions and mono 22050 Hz lengths checked out at 194.70, 284.74 and 271.85 seconds.

The director logged The Lantern in the Valley after That Old Road. Both shifts use Kit31/0-36.mp3. The private automatic transcript in Games/tmp/llr-sets/lantern.txt suggests a photograph at 19 seconds, three winters near 67, imagined footsteps near 163 and a silver cross near 191. The introduction names no singer. Aaron's reading of Ruby singing for Len fits the vigil in [Len's story](../../characters/len-mercer.md). Treat the desert journey as part of the ballad. The recording remains unchanged.

SHA256
    2e5c0197ecb648bed3ce425ae8fee50e7c6d35a31b401ba5ec73a6d51b70bca4  LastLightCapital.esp
    e00c80aa4b53fdb2249f661e226fff8ea95173aeb3a42f1f69e26511b3f2b0b9  Sound/fx/LastLight/Capital/moretti.wav
    bfb9592116f4e8a026fb38a17e3c01095f2f87011983564663b86657e9ff44c2  Sound/fx/LastLight/Capital/nails1.wav
    435d7a49d5dff4493e228396dbc764914f339841194d3c3e16fff5badb535e6e  Sound/fx/LastLight/Capital/velvet.wav
    92d701d1462c935c271cdaa6ae380812d1bd33b0d3881b24a42673741c758b93  RadioDominion/LastLight/Kit31/0-36.mp3
