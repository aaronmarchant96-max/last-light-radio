#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
: "${W:?Set absolute Games build directory}" "${T:?Set TTW directory}"
mkdir -p "$W"
export TMPDIR="$W" PYTHONDONTWRITEBYTECODE=1
test ! -e "$W/stage"
fetch() {
    if [ ! -f "$W/$1" ]; then
        curl -fsSL "$2" -o "$W/$1.part"
        mv "$W/$1.part" "$W/$1"
    fi
    echo "$3  $W/$1" | sha256sum -c -
}
fetch python.zip https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-win32.zip 084b9eb24cb848605c895d05b738fbc2572efc8b4c18c415a824065864a2b853
fetch miniaudio.h https://raw.githubusercontent.com/mackron/miniaudio/0.11.22/miniaudio.h 9019743287e443c55e5737a7297f38e5e358561701d6db2d905afb114390c410
bash compile.sh
out="$W/stage/LastLight"
python3 -m zipfile -e "$W/python.zip" "$out"
cp -r bridge/NVSE "$W/stage/"
cp runtime/*.py README.md "$out/"
tail -18 "$W/miniaudio.h" | sed '1d;$d' > "$out/miniaudio-license.txt"
python3 export_bank.py "$T" "$out"
python3 verify.py "$W/stage"
python3 package.py "$W/stage" "$W/release"
