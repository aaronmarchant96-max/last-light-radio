# Overnight music

Three Ink Spots records add nine minutes to the overnight selection, including a duet with Ella Fitzgerald.

From midnight until six, the director reads the installed stereo song files directly from the local licensed music folder. The [patch](../../fallout-mod/scripts/ink-spots.patch) contains no recordings. All thirteen songs participate in the eleven-song repeat exclusion during uninterrupted overnight rotation.

From Games/TTW run python3 -B RadioDominion/LastLight/test_director.py. The staged suite passed with 798 nighttime selections. The service last-light-radio runs python3 -B RadioDominion/LastLight/director.py. The previous scripts are in Games/tmp/llr-ink/before. Playback in game remains unconfirmed.

Installed SHA256

    cf9f78280ca2b5b7a2a0f82b1591b7350fbc071dc87b683721e7ca4fec42d3da  director.py
    ea5f7f0332be040b92385d6c1bdc9dc89c72d4ae00be16701be3e220705b93c6  test_director.py
    c70c7d300d0cd4e0cc29c59151b0b0f0fb73170a339c181e49276103f577343f  mus_inkspots_idont.mp3
    1252de75c39a8e32a1a0dd3045943bbc437b7b1c754701e04d0da546f562832c  mus_inkspots_maybe.mp3
    aa61afb5a6ba02939a2a5314a695682d53a6c9630bda39cff70d64b41bce5e55  mus_ellafitzgerald_into.mp3
