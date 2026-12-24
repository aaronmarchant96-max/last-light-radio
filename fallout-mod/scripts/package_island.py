"""Package a private island build from Games/TTW. No profile or upload changes."""
import argparse
import hashlib
from pathlib import Path
import re
import struct
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from llr_records import fields

PLUGIN = "LastLightIsland.esp"
FILES = [
    PLUGIN, "textures/llr/paper_n.dds",
    *(f"textures/llr/print{i}.dds" for i in range(5)),
    *(f"sound/fx/llr/home{name}.wav" for name in
      ("Motor", "Overhead", "Pier", "Plumbing", "Shutter", "Treads")),
]


def package(source, reference, output):
    data = {}
    for name in sorted(FILES):
        payload = (source / name).read_bytes()
        if not payload or payload != (reference / name).read_bytes():
            raise ValueError(f"Empty file or build mismatch: {name}")
        data[name] = payload
    plugin = data[PLUGIN]
    size = struct.unpack_from("<I", plugin, 4)[0]
    masters = [v.rstrip(b"\0").decode() for k, v in fields(plugin[24:24+size]) if k == "MAST"]
    order = Path("profiles/TTW-LLR-Floor-Test/plugins.txt").read_text().splitlines()
    if not masters or any(not m.endswith(".esm") for m in masters):
        raise ValueError(f"Unexpected island dependencies: {masters}")
    if [m for m in order if m in masters] != masters:
        raise ValueError("Missing or out-of-order masters")
    assets = {v[:-1].decode().replace(chr(92), "/").lower()
              for v in re.findall(rb"(?i)(?:fx\\)?llr\\[^\x00]+\.(?:dds|wav)\x00", plugin)
              }
    if assets != {name.split("/", 1)[1].lower() for name in data if name != PLUGIN}:
        raise ValueError(f"Review the island asset list: {assets}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "x") as archive:
        for name, payload in data.items():
            archive.writestr(ZipInfo(name), payload, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(output) as archive:
        if archive.namelist() != list(data) or any(archive.read(n) != d for n, d in data.items()):
            raise ValueError("Archive contents differ from build")
    data[output.name] = output.read_bytes()
    manifest = "".join(f"{hashlib.sha256(d).hexdigest()}  {n}\n" for n, d in data.items())
    output.with_suffix(".sha256").write_text(manifest)
    print(manifest.splitlines()[-1], len(masters), "masters")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package(args.source, Path("mods/Last Light - Island Floor Test"), args.output)
