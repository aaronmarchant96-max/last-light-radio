# The Windowsill audition

Open Last Light - Ruby and Frank - The Windowsill.mp3 in Recents. This call has no slot in the live rotation.

The Beelink rendered the existing Ruby and Frank voices from extra.json in the frank-doyle/windowsill workspace. The local mix preserves their original speeds and internal pauses. Ruby stays on the studio channel. Frank's transmission opens at about six seconds with a brief carrier and a 220 to 3900 Hz filter.

## Checks

Run bash build.sh in Games/tmp/ruby-frank-call. The decoded MP3 measured 40.79 seconds, -18.2 LUFS and -2.3 dBTP. Automatic transcription recovered all 13 turns. Performance and pacing await listener review.

    82d5d48da5b817dd0a6f6cce800dcc08123f5e19fe277d26c631e17ba123513d  windowsill.mp3

## Softer radio audition

The first audition had acceptable cadence but Frank sounded cut off and the tomato lacked context. Keep the timing for comparison. The revised filter passes 180 to 4900 Hz and fades carrier noise over 240 ms. The old trim removed only near-silence. If words still sound clipped, review the original voice takes.

Run bash soft.sh in the same directory. All 13 start times match the original to 0.01 seconds. The Windowsill - Softer Radio.mp3 measured -18.2 LUFS and -2.4 dBTP.

    e4fd8d9b30741f6f0b6dcc68640590a88d310b036ba44c23fbb927071b74abb5  soft.mp3
