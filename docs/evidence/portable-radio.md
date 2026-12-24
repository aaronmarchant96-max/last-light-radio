# Portable radio test, December 22, 2026

The studio save opened and the station played music. The game starts its own player. The original island profile still uses the local service.

## Test setup

Steam 22380 on Linux with Proton Experimental starts Mod Organizer 2 using --profile TTW-LLR-Portable-Alpha run -e "New Vegas". This is an isolated clone of TTW-LLR-Island-Night. Last Light - Portable Alpha wins file conflicts. The setup script requests LastLightIsland.esp before LLRKitVisit.esp and LLRIslandFerry.esp. The [subsequent disk audit](release-audit.md) found the reverse in both saved lists. The effective engine order is unverified.

After starting Mod Organizer with an empty saves directory, copying a save during play left it unavailable. Restarting with llrpreradio01.fos and llrpreradio01.nvse already present loaded the studio facing Kit. The original and test save hashes matched. Run profile.py only to create a missing profile on this workstation. It now copies both files before launch. No saves ship in the archives.

Load llrpreradio01, open Data, Radio and toggle Last Light Radio. Check LastLightPortableState.txt for off and 0 or 1. Check radio.log in the per-user LastLightRadio folder. The companion uses the game process ID for shutdown. The first game exit logged Stopped. The existing Linux service stayed active with LastLightState.txt unchanged since 01:10. The portable process opened all 203 blocks including ten optional game tracks. Native Windows, clean third-party installation, long play sessions and public asset permissions remain unverified.

## Measurements

The game log reported LastLight.dll loaded correctly. The second companion logged the following events in UTC.

    17:50:04 Ready 203 blocks. Parent 540
    17:51:21 On air 0-Neon at 6.58
    17:51:30 Tuned out
    17:51:42 On air 0-Neon at 28.49
    17:51:51 Tuned out
    17:52:06 On air 0-Neon at 52.54
    17:52:15 Tuned out

PipeWire output stream 8491 belonged to the Python companion. A two-second pw-record sample targeted that stream at 44100 Hz, stereo signed 16-bit. FFmpeg volumedetect counted 173520 samples, mean -27.4 dB and peak -11.3 dB. No recording retained.

## Build and verify

From fallout-mod/portable set T to the local TTW root and W to a fresh absolute scratch directory on Games. Use Python 3.11+, curl, FFmpeg, GCC and i686-w64-mingw32-gcc. Run bash build.sh. It downloads pinned dependencies, compiles both libraries and the plugin, exports local audio, tests the staged files, then writes W/release. The private source recordings are required. Generated binaries may differ by build timestamp. Check the staged bank with python3 verify.py "$W/stage". The offline run verified 189 audio files, 193 available blocks, 5000 simulated transitions and 172 distinct selections. It also rejected stale and malformed clocks and recovered from corrupt history.

The installed test and Games/TTW/releases/private/portable-0.1 matched across all 47 runtime and 190 bank entries. Run sha256sum -c SHA256SUMS in that folder.

    2e018f8267d010fc25e167796b4970f4e56dd1ab4b66722fecc066b01b7fbe4a  Last-Light-Portable-0.1-runtime.zip
    827739f5fc467ab150a3d15a324d05053ea02513e5ba7f078dfec24376c82ced  Last-Light-Portable-0.1-bank.zip
    f0acf3f6494c5c6fb1908bc2e002a9b2243f31a428f0393f00640d1118a7b84c  NVSE/Plugins/LastLight.dll
    792d8ee70cffb87bc54818de09f9b62c8e526aeef64ce976ab8320f67eb49533  LastLight/audio.dll
    266d7c74c801787487c229d39f4865aff7742558786d50697adc1bae4dc195a2  LastLight/station.json
    2c5b6020ad64c1a35eac3495f06319b8caf061b2d1362d6ae19add0b74e6b076  ../../profiles/TTW-LLR-Portable-Alpha/saves/llrpreradio01.fos

A clean build from source reproduced the bank byte for byte. The second simulation selected 173 distinct blocks in 5000 transitions. The invalid rotation warning comes from the deliberate corrupt history test. The second runtime archive differed from the installed candidate and was discarded. The recorded hashes above identify the private in-game test build. A temporary profile creation test also matched both input save files byte for byte.
