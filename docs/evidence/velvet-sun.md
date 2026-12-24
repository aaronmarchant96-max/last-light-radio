# Somewhere the Sun Still Shines

The music master keeps the whole fade. Downloads links to the file under Games/TTW/backups/velvet-sun. The [daytime introduction](dec18-songs.md) is installed separately.

The capture was 2026-12-18 15-17-08.mp4. Decode the stereo audio at 48000 Hz with ffmpeg, apply atrim=start_sample=76800 and encode FLAC with sample format s32. The removed frames were all zero. Comparing decoded float samples with the retained source gives a peak difference below 0.00000012 over 302.869 seconds. The first peak above -60 dBFS is 0.188 seconds into the master. Account for that lead when spacing the guitar two seconds after Ruby.

Run sha256sum on the capture and the Downloads link. Expected hashes in order

    b936cd124fc9132c0e0ad7663e09959bed8f91082563ad2f2437458166756251
    f90f4dce3202737435a0ea519ba0080fe25dfd070bbbee2c8d1c0a9737aa0a87
