#!/bin/bash
set -eu
cd "$(dirname "$0")"
: "${W:?Set W to the build directory on the Games partition}"
export TMPDIR="$W"
mkdir -p "$W/stage/LastLight"
echo "9019743287e443c55e5737a7297f38e5e358561701d6db2d905afb114390c410  $W/miniaudio.h" | sha256sum -c -
cc -I"$W" -O2 -fPIC -shared -fvisibility=hidden audio.c -o "$W/audio.so" -ldl -lm -pthread &
native=$!
i686-w64-mingw32-gcc -I"$W" -O2 -static-libgcc -shared -s audio.c -o "$W/stage/LastLight/audio.dll" -lole32 -luuid -lwinmm
wait "$native"
mkdir -p "$W/stage/NVSE/Plugins"
i686-w64-mingw32-gcc -std=c11 -Wall -Werror -Os -shared -static-libgcc -s bridge.c -o "$W/stage/NVSE/Plugins/LastLight.dll"
