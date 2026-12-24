"""Read native TTW reports without writing receipts or changing playback."""
import math
from pathlib import Path
import sys
import time

from purity_radio import read


def check(game):
    state = game / "LastLightState.txt"
    clock = None
    try:
        _, hour, day, _ = state.read_text().split()
        if 0 <= time.time() - state.stat().st_mtime <= 3:
            clock = math.floor(float(day)) * 24 + float(hour)
    except (ValueError, OverflowError, OSError):
        pass
    print("Clock", "live" if clock is not None else "missing, stale or invalid")
    token = None
    good = True
    for name, fields in (("Frank", ("lost", "heard")), ("Purity", ("pure", "road")),
                         ("Bruce", ("hired",))):
        path = game / f"LastLight{name}.txt"
        row = read(path, clock) if clock is not None else None
        if not path.exists():
            status = "missing"
        elif not row:
            status = "no live clock" if clock is None else "stale, malformed or clock mismatch"
        elif name != "Frank" and row[0] != token:
            status = "different load" if token else "no verified load"
        else:
            token = row[0]
            print(name, *(f"{key}={int(value)}" for key, value in zip(fields, row[1:])))
            continue
        print(name, status)
        good = False
    return good


if __name__ == "__main__":
    game = Path("../steam-library/steamapps/common/Fallout New Vegas")
    sys.exit(0 if check(game) else 1)
