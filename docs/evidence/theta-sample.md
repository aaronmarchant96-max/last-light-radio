# Wasteland Curiosities listening copy

The excerpt opens with Kit identifying the station and bringing Walter back on air. It ends after Walter describes his search. The transcript follows the production script and uses approximate cue times.

Aaron Marchant selected this AI-assisted fictional broadcast for the public portfolio. Both roles use Pocket TTS. The edit retains the 11.32-second return from break and the complete 168.271-second Walter interview mix from part two. A short fade follows the last line. The remaining fraction of a second is silence. No game audio, theme music or voice reference files are included. This preview grants no reuse rights.

## Verification

Run from the repository root with FFmpeg. Expect 34,560,000 decoded bytes at 48,000 frames per second, two channels, two bytes per sample. That is exactly 180 seconds.

    ffmpeg -v error -i samples/theta.mp3 -f s16le - | wc -c
    sha256sum samples/theta.mp3
    6b2016cf0ceedaef00a724ac06efc547a7180e6a685595513c7633e3b6f3d770  samples/theta.mp3

The source broadcast mix SHA256 was `71586b0e1e77c678678be76c24f37ad2ebc12c15a5eb1325664733fcd5e24dc3`. The raw production sessions remain private.

# The Theta Signal auditions

The interview and sign-off are separate previews. No station schedule changed. Listen to the three files in Downloads or Recents.

Kit uses his existing Pocket TTS reference. Walter uses the temporary bill_boerst preset with a 260 to 3750 Hz radio filter. The interview includes three seconds between Walter's retort and Kit's reply. The final question has four seconds of silence before Kit identifies himself.

The closing music is the 86.37 to 102.37 second excerpt of Wasteland Static with a short lead fade and 3.2 second tail fade. Only the spoken sign-off mix includes the synthesized beacon. The full instrumental stays in Downloads. The tape in the eventual interview should use the same beacon.

## Checks

Working directory on the Games partition is Games/tmp/curiosities/theta. Run bash build.sh and bash end.sh there to rebuild from the saved voice takes and decoded instrumental. Matching Downloads names and decoded MP3 measurements follow.

    scene.mp3  Theta Signal - Kit and Walter.mp3       57.94 s  -17.7 LUFS  -2.2 dBTP
    theme.mp3  Wasteland Static - Closing Theme.mp3    16.00 s  -17.3 LUFS  -3.3 dBTP
    outro.mp3  Theta Signal - Kit Sign-off.mp3         37.38 s  -16.1 LUFS  -3.3 dBTP

    0ff57ca10082ec03f9cc744f47d637046fc8e327c741acecf20ca66c792cf71e  scene.mp3
    0b9b543d191fab1954c10ab83b8c1137c79c13e8e20885fec3ef81832ba4d90c  theme.mp3
    82dd671b3aa7de328fd44479b7c8dc9a56c9715d0556a1d0495cedc446356cf7  outro.mp3

Automated transcription recognized the sign-off. The interview transcript missed "Nothing" after "No static" but the isolated Walter take transcribed correctly. Check that word by ear before final release.

## Take 2 supersedes the first timing pass

The first pass sounded uneven to Aaron. Both voices now share a filter and compressor. Shorter internal gaps and a 0.62 second beat after Walter's retort bring the dialogue to 42.92 seconds. Walter remains a scratch voice. The final question now takes a short pause. The long gap follows the music.

Run tight.py with the local buck-live environment, then bash back.sh in the same working directory. The transition demo returns to Kit and the Ink Spots. Its final fade limits the local preview only. A broadcast should play the full record. No live scheduling changes.

    tight.mp3   -18.9 LUFS  -2.3 dBTP
    return.mp3  -17.1 LUFS  -3.2 dBTP  silence below -60 dB from 32.50 to 35.63 seconds
    43c8dfbd8ed062ac689a62c7f3c8a0b689042ec44782440d0935c5b81163bf11  tight.mp3
    7bd77e1463314b3372275d9741d0b23b52e8fc5be447c9fc022c95fefc831f7a  return.mp3

## Walter's New York audition

Play Theta - Walter New York.mp3 in Recents. The new Walter recalls Eddie telling him to mind the radio and explains why he went back. These alternate readings are for comparison only. The episode script and live rotation remain unchanged.

The Beelink rendered Walter from the supplied 6.84 second reference using Pocket TTS. All six Kit source takes matched the prior files byte for byte. The "Gone where?" exchange keeps the prior wording. The other changes are in lines.json under Games/tmp/curiosities/theta/ny. Run bash build.sh there to rebuild from the saved takes.

The full transcript heard "right enough" where the isolated Walter take transcribed "bright enough." Check that consonant by ear near 12 seconds before finalizing.

    walter-ny.mp3  49.53 s  -18.9 LUFS  -3.2 dBTP
    e64445241790099efde170b6bef5a258fc7e6074f20b417392f37c45d2746f0a

## New York pacing edit

The 59-second audition in Recents restores Walter's original hesitations and leaves Kit at the previous speed. The episode and station are unchanged.

Reference for timing only: [Art Bell with Mel Waters, February 21, 1997](https://artbellarchive.org/episode/february-21-1997-contact-and-disclosure-steven-m-greer-mels-hole-mel-waters?play=1&t=9420). Measured 02:37:00 through 02:39:00 against the transcript. The reply at 02:37:14 follows immediately. Around 02:37:21.46 a one-second gap below -40 dBFS falls within a longer answer. No archive audio is in the audition.

Run bash natural.sh in Games/tmp/curiosities/theta/ny. Walter uses 90 to 100 percent tempo with pitch preserved. Kit uses the prior processor. Review "bright enough" around 16 seconds because the mix transcription still reads "right enough."

    natural.mp3  59.32 s  -19.5 LUFS  -3.8 dBTP
    fbc07098fe3517a8f3e52fb69e6cfd48a0401e6b6ccb65d3d5ac43b242f7a725

## Original speed comparison

Aaron reported robotic sound on the 59-second audition. Use Theta - Walter Original Speed.mp3 in Recents for comparison. This reuses the raw voice takes and the same gaps, removing the Rubber Band tempo adjustment. Whether the artifact is in the synthesis itself remains to be checked by ear. Run bash untouched.sh in the same ny directory.

    untouched.mp3  -19.8 LUFS  -3.8 dBTP
    78913bc8396aaa6f49bff70812d55465e308337dda7cc99b093ce1d3908d368d
