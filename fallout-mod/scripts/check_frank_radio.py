"""Run with TTW as the working directory. Never edit the active rotation."""
import os
import sys
import tempfile
import types
from pathlib import Path
from unittest.mock import Mock, patch

root = Path("RadioDominion/LastLight")
sys.path.insert(0, str(root))
import frank_radio as radio

d = types.ModuleType("director")
d.__file__ = str(root / "director.py")
exec(Path(sys.argv[1] if len(sys.argv) > 1 else d.__file__).read_text(), d.__dict__)
clips = d.catalogue()
radio.register(clips, root / "Frank")
calls = {key for key in clips if key.startswith("frank-")}
assert len(calls) == 5
for key in calls:
    start, end = clips[key]['frank']
    assert 1 < start < end < clips[key]['length']
    assert end - start >= 1.1, key
    with tempfile.TemporaryDirectory() as directory:
        probe = radio.Listener(Path(directory))
        probe.receipt.parent.mkdir(parents=True)
        probe.signal.write_text("1234567 0 0 1.5")
        probe.poll({'now': None}, clips, 36, None, None, True)
        audio = Mock()
        audio.poll.return_value = None
        with patch.object(radio.time, 'monotonic') as clock:
            for offset in (.1, start - .1, start + .15, start + .89, start + .95):
                clock.return_value = offset
                probe.poll({'now': key, 'offset': offset, 'serial': 1},
                           clips, 36, audio, 1, True)
                if offset < start + .95:
                    assert not probe.receipt.exists(), key
        assert probe.receipt.read_text() == "1234567", key
    assert not d.eligible(clips[key], {}, 12, None)
    assert not d.eligible(clips[key], {"_frank_live": True}, 3, None)
    assert d.eligible(clips[key], {"_frank_live": True}, 12, None)
state = d.initial()
state['seed'] = 'check'
seen = set()
gap = 0
for _ in range(150):
    state.update(turn=0, couple_left=0)
    d.choose(state, clips, 12, {"_frank_live": True})
    if state['now'] in calls:
        assert gap >= 2 or not seen
        seen.add(state['now'])
        gap = 0
    else:
        gap += 1
assert seen == calls

with tempfile.TemporaryDirectory() as tmp:
    listener = radio.Listener(Path(tmp))
    listener.receipt.parent.mkdir(parents=True)
    path = listener.signal
    for invalid in (None, "", "1234567 1 0 1.5", "1234567 0 0 nan", "1234567 0 0 0.5"):
        if invalid is not None:
            path.write_text(invalid)
        assert not radio.heartbeat(path, 36)
    path.write_text("1234567 0 0 1.5")
    os.utime(path, (0, 0))
    assert not radio.heartbeat(path, 36)
    path.write_text("1234567 0 0 1.5")
    state = d.initial()
    state.update(turn=0, couple_left=0)
    assert not listener.poll(state, clips, 36, None, None, False)
    assert listener.poll(state, clips, 36, None, None, True)
    d.advance(state, clips, 36, {"_frank_live": True}, 0)
    assert state['now'] in calls
    player = Mock()
    player.poll.return_value = None
    def tick():
        return listener.poll(state, clips, 36, player, state['serial'], True)
    state['offset'] = clips[state['now']]['frank'][0] + .2
    with patch.object(radio.time, 'monotonic', side_effect=[10, 10.85]):
        tick()
        assert not listener.receipt.exists()
        state['offset'] += .85
        tick()
    assert listener.receipt.read_text() == "1234567"
    saved = Path(tmp) / 'snapshot.json'
    d.save(state, saved)
    assert d.restore(clips, saved)['now'] is None
    path.write_text("1234567 1 1 1.5")
    assert not tick() and state['now'] is None
    for _ in range(200):
        d.choose(state, clips, 36, {})
        assert state['now'] not in calls
    state['now'] = 'frank-0'
    path.write_text("2234567 0 0 1.5")
    assert tick() and state['now'] is None
    assert listener.receipt.read_text() == "1234567"
print("PASS all five calls, daytime, spacing, heard receipt, stale state, quest cutoff and reload")
