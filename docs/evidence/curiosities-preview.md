# Comparing the two openings

Play Wasteland Curiosities - Kit vs Announcer.mp3 in Downloads. Kit opens, followed by the alternate announcer at 25.5 seconds. Neither is in rotation.

Each cut runs 24.5 seconds. Kit uses the Beelink voice reference and an extended Desert Frequencies bed. The alternate uses seconds 6 through 30.5 of the supplied Wasteland Curiosities recording with fades. Different music limits direct voice comparison. The original downloads are unchanged.

## Playback check

The working files are in Games/tmp/curiosities. The comparison lowers Kit.wav by 1.1 dB, adds one second of silence, then appends Alt.wav. Verify the encoded comparison with ffmpeg.

    ffmpeg -i "$HOME/Downloads/Wasteland Curiosities - Kit vs Announcer.mp3" -af ebur128=peak=true -f null -
    Integrated -17.0 LUFS, true peak -2.8 dBTP
    SHA256 49245659a0f160377301dd836beb76f4c2a3223f28ec0655f5c4f845b0cfc61f

## Second announcer take

Wasteland Curiosities (1).mp3 transcribed cleanly on both previously ambiguous phrases. Preview only. The new cut uses the same window and fades with 3.5 dB attenuation. Announcer 1 vs 2 switches at 25.5 seconds.

    7d0787ed967934974cd0fbfdc99bd93ef5ef24404051104b84db8ca4284d0ca0  /home/aaron/Downloads/Wasteland Curiosities - Take 2 Preview.mp3
    fe0f1a506e718f18d9d76d06747dcf5e83124325edac39e848ac09d12acc505a  /home/aaron/Downloads/Wasteland Curiosities - Announcer 1 vs 2.mp3
