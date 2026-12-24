"""Package the current Mercer Landing island with the existing portable station archives.

No profile, upload, or publication changes. Output stays on the Games partition.
"""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import struct
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from llr_records import fields

REQUIRED = [
    "CustomPipboyRadio.esm",
    "LastLightIsland.esp",
    "LLRStudio.esp",
    "LLRKitVisit.esp",
    "LLRIslandFerry.esp",
    "LLRRubyVisit.esp",
]
ORDER = [
    "LastLightIsland.esp",
    "LLRStudio.esp",
    "LLRKitVisit.esp",
    "LLRIslandFerry.esp",
    "LLRRubyVisit.esp",
]
PORTABLE = [
    "Last-Light-Portable-0.1-runtime.zip",
    "Last-Light-Portable-0.1-bank.zip",
]


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def masters(plugin):
    size = struct.unpack_from("<I", plugin, 4)[0]
    return [
        value.rstrip(b"\0").decode()
        for key, value in fields(plugin[24:24 + size])
        if key == "MAST"
    ]


def collect(source):
    files = {}
    for path in sorted(source.rglob("*")):
        if path.is_file():
            files[path.relative_to(source).as_posix()] = path.read_bytes()
    missing = [name for name in REQUIRED if name not in files]
    if missing:
        raise ValueError(f"Missing required files: {missing}")
    if any(not payload for payload in files.values()):
        raise ValueError("Empty file in Mercer Landing source")
    return files


def check_order(files, plugins):
    active = [
        line.strip()
        for line in plugins.read_text(encoding="utf-8-sig").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    if "CustomPipboyRadio.esm" not in active:
        raise ValueError("CustomPipboyRadio.esm is not active")
    positions = [active.index(name) for name in ORDER]
    if positions != sorted(positions):
        raise ValueError(f"Plugin order is wrong: {ORDER}")
    if active.index("CustomPipboyRadio.esm") > active.index("LastLightIsland.esp"):
        raise ValueError("CustomPipboyRadio.esm must load before LastLightIsland.esp")
    for name in REQUIRED:
        declared = masters(files[name])
        if name.endswith(".esp") and any(master not in active for master in declared):
            raise ValueError(f"{name} masters missing from plugins.txt: {declared}")
        earlier = set(active[: active.index(name)])
        missing_earlier = [master for master in declared if master not in earlier]
        if missing_earlier:
            raise ValueError(f"{name} masters must load earlier: {missing_earlier}")


def write_zip(output, files):
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "x") as archive:
        for name, payload in files.items():
            archive.writestr(ZipInfo(name), payload, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(output) as archive:
        if archive.namelist() != list(files) or any(archive.read(name) != payload for name, payload in files.items()):
            raise ValueError("Archive contents differ from source")


def link_or_copy(source, dest):
    if dest.exists():
        if sha256(dest) != sha256(source):
            raise ValueError(f"Existing portable archive differs: {dest.name}")
        return
    try:
        os.link(source, dest)
    except OSError:
        shutil.copy2(source, dest)


def package(source, plugins, portable_dir, output_dir):
    free = shutil.disk_usage(output_dir.parent if output_dir.parent.exists() else source).free
    if free < 1400 * 1024 ** 2:
        raise OSError("Games volume reserve")
    files = collect(source)
    check_order(files, plugins)
    output_dir.mkdir(parents=True, exist_ok=True)
    island = output_dir / "Last-Light-Mercer-0.1-island.zip"
    write_zip(island, files)
    for name in PORTABLE:
        link_or_copy(portable_dir / name, output_dir / name)
    lines = []
    for path in [island, *(output_dir / name for name in PORTABLE)]:
        lines.append(f"{sha256(path)}  {path.name}")
    (output_dir / "SHA256SUMS").write_text("\n".join(lines) + "\n")
    island_lines = [
        f"{hashlib.sha256(payload).hexdigest()}  {name}"
        for name, payload in files.items()
    ]
    (output_dir / "ISLAND-SHA256SUMS").write_text("\n".join(island_lines) + "\n")
    print(f"{sha256(island)}  {island.name}")
    print(len(files), "island files")
    return island


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument(
        "--plugins",
        type=Path,
        default=Path("profiles/TTW-LLR-Mercer-Landing/plugins.txt"),
    )
    parser.add_argument(
        "--portable",
        type=Path,
        default=Path("releases/private/portable-0.1"),
    )
    args = parser.parse_args()
    package(args.source, args.plugins, args.portable, args.output_dir)
