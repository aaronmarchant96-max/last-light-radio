"""Daytime call bank. No quest heartbeat means no live calls."""
import hashlib
import math
import time

# Durations are seconds. The final pair bounds Frank's spoken line used for the receipt.
CALLS = (
    ("A Good Time", 34.965, 7.325, 9.175),
    ("Just Me and Steve", 30.06, 5.185, 9.105),
    ("A Forecast", 24.87, 2.335, 5.745),
    ("Directions", 29.76, 2.865, 8.065),
    ("A Postcard", 29.0, 3.425, 7.405),
)


def register(clips, bank):
    try:
        hashes = {name: digest for digest, name in
                  (row.split() for row in (bank/'SHA256SUMS').read_text().splitlines())}
        for number, (title, length, start, end) in enumerate(CALLS):
            path = bank/f'{number}.mp3'
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != hashes.get(path.name):
                continue
            clips[f'frank-{number}'] = dict(
                key='0', kind='couple', title='Frank Doyle - '+title,
                source=str(path), start=0., length=length, days=7, lo=6, hi=24,
                needs={'frank_live': True}, frank=(start, end))
    except (OSError, ValueError):
        return


def heartbeat(path, clock):
    try:
        if not 0 <= time.time() - path.stat().st_mtime <= 2.5:
            return None
        token, dead, heard, day = path.read_text().split()
        game_day = float(day)
        if (not token.isdecimal() or len(token) != 7 or dead != '0'
                or heard not in ('0', '1') or not math.isfinite(game_day)
                or abs(game_day*24-clock) > .05):
            return None
        return token, heard == '1'
    except (OSError, ValueError):
        return None


def candidates(ids, pool, state):
    # Use a normal presenter slot. Separate Frank's calls by two full slots.
    calls = [i for i in ids if 'frank' in pool[i]]
    other = [i for i in ids if 'frank' not in pool[i]]
    if calls and not state.get('frank_gap', 0):
        return calls
    return other or calls


class Listener:
    def __init__(self, game):
        self.signal = game/'LastLightFrank.txt'
        self.receipt = game/'Data'/'NVSE'/'Plugins'/'LastLightFrankHeard.txt'
        self.session = self.started = None
        self.sent = None

    def poll(self, state, clips, clock, player, active, tuned):
        status = heartbeat(self.signal, clock)
        clip = clips.get(state['now'], {})
        token = status[0] if status else None
        if 'frank' in clip and (not token or token != self.session or not tuned):
            state['now'] = None
        self.session = token
        if (not token or not tuned or status[1] or token == self.sent
                or state['now'] is None or 'frank' not in clip or not player
                or active != state['serial'] or player.poll() is not None):
            self.started = None
            return bool(token and tuned)
        start, end = clip['frank']
        # Require continuous playback inside Frank's selected line, not merely selection.
        now = time.monotonic()
        if not start+.15 <= state['offset'] <= end:
            self.started = None
        elif self.started is None or self.started[0] != active:
            self.started = active, now
        elif now-self.started[1] >= .75:
            try:
                tmp = self.receipt.with_suffix('.tmp')
                tmp.write_text(token)
                tmp.replace(self.receipt)
                self.sent = token
            except OSError:
                self.started = None
        return True
