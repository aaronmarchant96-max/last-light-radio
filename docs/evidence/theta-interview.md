# Timing the long interview

The [working script](../../radio/after-midnight/theta-interview-draft.md) fits three recording sessions and a single uninterrupted broadcast. Keep the same microphone settings across sessions. Leave the caller connected at the joins.

## Recording plan

1. End the first session on the value of salvage. Carry the room sound straight into Kit asking whether they headed north.
2. Finish the second when Walter says he already looked behind the wreck. For a pickup, also record his next sentence in the same breath.
3. Start with Walter volunteering that he went back the next morning. Let Kit catch him on that detail. Use the pickup once. Leave the tin under the bed without commentary. Play the tape twice within the 10 to 12 second cue.

The two new personal details most likely to affect future scripts are the surname and the prior appeal. This draft assigns Briggs to Walter. Eddie's surname is open. The previous audition used Edward Briggs. Ruby reading the letter is backstory here, not an implemented earlier broadcast. The borrowed receiver on trip four replaces the earlier explanation. The opening can stand on its own for first-time listeners.

## Timing check

The earlier New York audition at original speed contains 179 whitespace-delimited words in about 56 seconds, roughly 192 words per minute. The listener found that rushed. Budget 160 to 180 spoken words per minute including conversational gaps. Add 24.5 seconds for the opening, 10 to 12 seconds for tape and 16 seconds for the closing music. Allow three seconds after the fade before the next presenter link. These are planning estimates. See the [assembled interview](#complete-interview-take-1) for actual timings.

Run from the project root to count dialogue including continuation paragraphs.

    python3 - <<'PY'
    import re
    from pathlib import Path
    draft = Path('radio/after-midnight/theta-interview-draft.md').read_text().split('## Production directions')[0]
    for reel in draft.split('## Reel ')[1:]:
        body = reel.split('\n',1)[1]
        print(len(re.sub(r'(?m)^#.*|^(KIT|WALTER):|\[.*?\]', '', body).split()))
    PY

## Part 1 listening copy

The Theta Signal - Part 1.mp3 and its matching Markdown cue sheet are in Downloads. Aaron locked Take 1 on December 18 after replaying the original listening copy. The Downloads MP3 matches the selected mix. Preserve the opening and original caller treatment. Take 2 remains an alternate.

Games/TTW/backups/theta-part1-take1-approved holds the verified listening copy, lossless master, cue sheet, timing data and build scripts. Run sha256sum -c SHA256SUMS there before assembly.

    reel1.wav  e3c906734126d0708a43b7fc93294ca965dfd756fb521242e3fef5c9a801bcad

The latest script counts are 560, 501 and 571 words. Ruby's letter remains backstory. Kit raises the distress-call interpretation himself during the tape discussion in section three.

The Beelink rendered 37 turns from voice.json under Games/RadioDominion/Glasses/theta-reel1 with the established Kit and New York Walter references. The local Games/tmp/curiosities/theta/reel1 directory holds the takes, audit.log and mix. Run bash build.sh and python3 cues.py there. The mix uses the second announcer opening, natural voice speed and a light carrier. No generated laughter or interview score. The end leaves space for a direct join to section two.

Automated transcription covered all 37 turns. Review "busted to hell" and "sometimes we'd get" by ear. The recognizer returned "the" for "to" and "we" for "we'd". The cue sheet shows intended speech, not an exact transcript.

    reel1.mp3  210.74 s  -17.2 LUFS  -3.3 dBTP
    5950b155ad2280e289eb3aa11df0c9179b5f355c8ffc81468e2902e2bf5ce681

## Part 1 Take 2

Retain this alternate for comparison only. Both remain off air.

Run bash build.sh in Games/tmp/curiosities/theta/reel1b with the original reel1/calls in place. Four overlaps use 10 ms active frames above -36 dBFS. Walter uses a 300 to 3500 Hz passband and light saturation. The room and caller beds run at -54 and -52 dBFS RMS respectively. The first 24.5 seconds of both decoded 24-bit WAV files matched. Automated transcription still misheard "That's it" after MDPL-13 and missed the final "it" before "Static?" Check those joins by ear.

    reel1.mp3  206.6 s  -17.5 LUFS  -4.1 dBTP
    c91a1709f38f9ca886b625a6ed2fe34ae5bd100582622ad962a000912c0e5a10

## Part 2 listening copy

Desktop playback started December 18. The Theta Signal - Part 2.mp3 and its cue sheet in Downloads link to Games/tmp/curiosities/theta/reel2. The Beelink rendered 40 turns from voice.json under Games/RadioDominion/Glasses/theta-reel2. Use the same Kit and New York Walter references as Take 1. Run bash finish.sh in reel2 with the original calls in place. See final.log, pace.log and audit.log there.

The [timing reference](theta-sample.md#new-york-pacing-edit) informed the short replies and pauses inside Walter's account. No speech was stretched. Both parts measure a 0.31 second median between active voices using 10 ms frames above -36 dBFS. Kit's "Sure" overlaps by about 50 ms. After Eddie disappears, the carrier continues for 2.27 seconds before Kit speaks. The 501 words run about 179 words per minute. Automated transcription checked all turns and heard "is" for "was" in Kit's question at 1:55. Check by ear. Part 2 ends on "I looked." The next morning line belongs to Part 3.

    reel2.mp3  167.61 s  -17.3 LUFS  -3.3 dBTP
    bc3d46867b8c54972852f9165a6a34f8b55eea2c5c96116bf8b52f5b83aa1f26
    reel2.wav
    af11028d9187f05806c73ab9e51c1aa28351e513a768faaab739461d3508860c

## Part 2 Take 2

Aaron flagged Kit's opening pitch and short word endings. Desktop playback of The Theta Signal - Part 2 - Take 2.mp3 started December 18. Approval is pending. The original mix remains available.

Only kit00 and kit02 changed recordings. Kit's first two median pitches in the mix went from 153 and 241 Hz to 114 and 121 Hz. These are Praat estimates, not a listening verdict. The first edit retained the available endings but Kit's "Sure" overlapped Walter by about 50 ms. The revision allows 180 ms between those active voices, adds space at three fast joins and keeps the median reply gap at 310 ms. No voice was time-stretched. Check by ear for any clipped syllables in the source performances.

In Games/tmp/curiosities/theta/reel2b run python3 -B select.py then bash finish.sh. The Beelink session is Glasses/theta-reel2-pitch. Local alternates kit00b and kit02c are in reel2/pitch/alt. From reel2 run PYTHONPATH=pitch ../../../buck-live/.venv/bin/python -B pitch/report.py ../reel1 ../reel2 ../reel2b. All other 38 voice files matched byte for byte.

    reel2b.mp3  168.27 s  -17.3 LUFS  -3.3 dBTP
    a7279d76dd3f5fc00f4221795d9f065c865d6ace2be3312e46ab3bb5f06ae39c
    reel2b.wav
    a453d6deafa44dc7fa6855286b7a75a4f16514b4ea1a905e16f6f931136f6df8

## Walter mix

The Downloads comparison repeats Walter's first answer, Take 2 followed by the revised mix. The full Walter mix is an audition. It reuses all 40 recordings at their original speed. It tests whether the processing contributes to the dry delivery. The performance itself remains open for review.

From Games/tmp/curiosities/theta/reel2c run bash finish.sh and ../../../buck-live/.venv/bin/python -B compare.py. The caller has a lower high-pass cutoff, lighter compression and quiet room reflections. The cue files match. Four sampled Kit lines matched sample for sample in the decoded mono masters. Walter's 90th to 10th percentile level spread rose from 15.6 to 18.4 dB across 100 ms windows above -40 dBFS.

    reel2c.mp3  168.27 s  -17.2 LUFS  -2.0 dBTP
    a65dbf239c1ddf27fe7a9979f4703b43074b39b84b6d0251814df113195f1db6
    reel2c.wav
    15313303ee1494fa4f6fe58cf60a0bf48fc08c911323cbf15e8ecbdcf133cd5e

## Two-part broadcast test

Tune to Last Light at any hour in TTW-LastLight-Test. The one-time mix keeps the approved opening and both recorded sections intact. Kit promises more of Walter's story next time, signs off and leaves the closing theme three seconds of quiet before returning to regular programming. No third section or beacon plays. Separate Part 1 and Part 2 Broadcast Test files in Downloads include a break and return for comparison.

The [test patch](../../fallout-mod/scripts/theta-review.patch) reads RadioDominion/LastLight/ThetaReview/queued.wav at service startup. Switching away pauses the test. Tuning back resumes it while the service runs. Completion renames the file to reviewed.wav. Restarting the service mid-test restarts the audition. To replay, rename reviewed.wav back to queued.wav and restart last-light-radio. The test is outside the regular 195 blocks.

Games/tmp/curiosities/theta/test18 contains build.py, voice.json, the Beelink theta-test18 voice takes, verification logs and before/director.py. Run ../../../buck-live/.venv/bin/python -B build.py and bash verify.sh there. The director regression suite and [silent playback test](../../fallout-mod/scripts/test_theta_preview.py) passed. Run the latter from Games/TTW with PYTHONPATH=RadioDominion/LastLight and python3 -BP. The installed waveform matched the assembly. In-game listening remains to be checked.

    queued.wav  409.78 s  -16.9 LUFS  -1.7 dBTP
    4b9d341b99758270eb573ff5f6b31d010d26f393e0a5fceee85084991d5943e2

December 18 launch. Steam initially reported the missing Proton prefix. Mounted the existing Games/TTW/fnv-prefix.ext4 and dialectic-server/server-storage.ext4 images. Verified both drive links, Steam 22380, the Mod Organizer TTW-LastLight-Test command and the Fallout New Vegas window. The service reported 195 regular blocks and queued.wav was waiting for tune-in. No save selected by the agent.

## Complete interview take 1

Part 3 opens on Walter saying he went back the next morning. The complete listening copy continues the approved first two parts without the temporary sign-off. The first two reels of PCM match the first 379 seconds of the prior test to the sample boundary. The new reel uses Kit and the New York Walter references with the Part 2 room response. No voice speed or pitch shifting was used on Part 3. Check Walter saying "Kit" at 2:50 in Part 3. Automated transcription heard "kid".

### Listening points

| Part 3 | Full | Check |
| --- | --- | --- |
| 0:00 | 6:19 | Return to the wreck and opening pitch |
| 0:40 | 6:59 | Money under the bed and the pause before Kit replies |
| 1:21 | 7:40 | Two cycles of the transmission in 11.45 seconds |
| 2:22 | 8:41 | Walter defending Eddie |
| 2:53 | 9:12 | Return to Kit alone |
| 3:21 | 9:40 | Final question |
| 3:37 | 9:56 | Theme and three seconds of silence |

### Reproduction and limits

Production folder on the Games volume is Games/tmp/curiosities/theta/reel3final. From that directory run bash render-mix.sh with the saved calls and the first two approved reels present. Run sha256sum -c sha256.txt. Voice sources were generated in the Beelink theta-reel3 and theta-reel3b sessions (alternate readings for Walter 00, 23 and 34). The signal uses local synthesis in tape.py. Automated transcription is a check for missed words. Aaron has not reviewed the performance. These files are for local listening only.

    reel3.mp3  236.513 seconds  -17.2 LUFS  -2.8 dBFS true peak
    4a6ee0ca3e0c7d89b4ad2ccaf0182d66eb0dff3abd0e9499ef815d8b47607341  reel3.mp3
    b97ac04fde6cdb5a91f345769594df062ffd6df209ad01d24c4b751af21b5479  reel3.wav

    complete.mp3  615.524 seconds  -17.2 LUFS  -2.0 dBFS true peak
    4834680e3497c25764b542d43b19d709a23108e7678fd08de2654364cc3b3f25  complete.mp3
    72013fa0e6c45d7c5395486594d3448aa04e7511f90dec8aa049b9491f559c1f  complete.wav

## Serialized broadcast

Listeners hear one part at a time between records. The local station continues with Part 3 because the December 18 two-part test finished. New stations begin with Part 1. The uninterrupted interview stays out of rotation.

The [scheduler patch](../../fallout-mod/scripts/theta-serial.patch) starts a part at the end of a song while tuned between 22:00 and 05:00 game time. Water news goes first. A part may finish past the cutoff. Tuning away saves the offset for a later music boundary. Progress belongs to the station rotation file shared by saves. After Part 3 the plain Velvet Valentines song plays if eligible, then the series waits seven game days.

The [builder](../../fallout-mod/scripts/build_theta_serial.py) runs from Games/tmp/curiosities/theta/serial19 with an empty ThetaSerial subdirectory and the existing local session folders. Part 3 includes a short Kit introduction before the approved script. The station loaded 202 blocks. In-game listening remains pending.

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py and run [check_theta_serial.py](../../fallout-mod/scripts/check_theta_serial.py) with PYTHONPATH pointing to the live LastLight directory. Both passed. The earlier director and rotation snapshot are under Games/TTW/backups/theta-serial19. For rollback stop the user service, restore both files and start the service again. Restoring the snapshot rewinds station history.

    c316b720786374cf2bd1199b66d1eb3378a4913f68c949fafa29176c01bba213  director.py
    bfa63b0c29b7418a76e264f4fac2bfbbe7c1b44877609b162f1b05368eeb1545  ThetaSerial/1.wav
    19ee6e8d4ded8d9e43c9a0ad5f6fe8fb2ea946ce52f39c6da5198fcfd05a88cb  ThetaSerial/2.wav
    cde0bb142715771529bebe76f4d155c2d23572a208b537ace5d4e5bc3e96875d  ThetaSerial/3.wav

## Closing revision

Part 3 Take 2 is a listening copy. The ending excerpt starts at 2:32. The first 154 seconds match Take 1 exactly in the lossless master. The closing music and three seconds of silence also match. The broadcast still uses Take 1.

From Games/tmp/curiosities/theta/close19 run bash review.sh and python3 -B verify_close.py, then sha256sum -c sha256.txt. Kit's last question and the distress call thought use one performance. Walter's goodbye and Kit's reflection and sign-off use new readings. Quiet gaps were shortened without altering speech speed. Check "You too, Kit" by ear, as automatic transcription still alternates between Kit and kid depending on context. Part 3 runs 227.055 seconds at -17.2 LUFS with a -2.8 dBFS true peak.

    74de6157555c2ea6a229dfddd19d0044991f5cc2599e1aa5bd1646fbcddd3ae6  closing.mp3
    af0defaaa8442de188e787999266a36fe0c39ec7e69639aac97ce71d5818811f  reel3.mp3
    0d7c6b4ffcc6c42aa5bc09ffcad1394515aa671a74d23cca4dc56db21f1ecc7a  complete.mp3
    04c449e3f03600b1f54e51fae6330b5af7b915139bb2cd9ccee9f55d861e999e  reel3.wav

## A Letter for Eddie

The morning appeal is a separate listening copy in Downloads. The sister's wording, the delivery of the caps and Thursday are draft additions. No change to the installed episode or schedule.

The six lines used the Ruby reference at Games/RadioDominion/Glasses/ruby.wav in the Beelink ruby-letter20 session. In Games/tmp/curiosities/theta/ruby-letter run bash build.sh with the saved takes, then sha256sum ruby.mp3. The mix measured -17.2 LUFS and -4.6 dBFS true peak. Automated transcription recovered the appeal and the transition into the letter. Performance review is pending.

    4aa53f2a49f00b0dd1663f4fcca7b28b5474662400183964b2490fa795ac7a5e  ruby.mp3

## Ruby and Kit

Ruby reads both letters. Kit interviews Walter separately. The original Kit dedication is preserved for rollback. The daytime appeal replaces the earlier audition's introduction. Both new recordings are in Downloads under Letters from the Wasteland.

The [director change](../../fallout-mod/scripts/letters20.patch) keeps the railway dedication at 18:00 to midnight with seven game days between plays. The appeal starts after an eligible song from 06:00 to noon while tuned, before a fresh Part 1. An unfinished serial takes priority. On completion the station saves the appeal time and waits at least 14 game days before another Part 1. A listener who only plays at night can still catch the interview. This uses station history shared across saves.

From Games/TTW run the [letters test](../../fallout-mod/scripts/check_letters.py) and check_theta_serial.py with PYTHONPATH set to the live LastLight directory. Both passed alongside test_director.py. Automated transcription confirmed Ruby's introductions. In-game listening is pending. The production files are in Games/tmp/curiosities/theta/letters20. The previous director, tests and state snapshot are under Games/TTW/backups/letters20.

    4c900ed1b32775fe83b7c01f5c4765e9fd36c8df01defacd3ae5d7ac24ada2f5  director.py
    ffdf9405ae1578939729603612a5e282278eb7ff8b1b901a2b3b7cc309c355e9  Letters/eddie.wav
    02f3d1cf4ea24f81fdd9e720b97f7a1a9aa791498613c60df39b40cebb63cff8  Letters/tracks.wav

## December 20 opening correction

Every station installment now opens with the same 24.5 seconds of music and narration. The complete listening copy still has one opening. The earlier standalone cuts of Parts 2 and 3 began with Kit speaking.

The [builder](../../fallout-mod/scripts/build_theta_serial.py) takes 1,176,000 stereo frames from the first reel. Both new files matched those frames byte for byte and retained the complete corresponding interview audio. The serial regression passed, including silent playback. The saved Part 3 offset was reset from 22.99 seconds to zero for the next eligible playback.

    ab9faec369232c783462d2e2bc022e126b80e0884ec68e10d01a1c5ed0ce864d  ThetaSerial/2.wav
    d94c3b1f4b0e57e0bca377c9e84e7c253a18febd7b75f4296912a67968794bd6  ThetaSerial/3.wav
