"""Unit tests for studio_visitor.py handoff guarantees."""
import tempfile
import time
from pathlib import Path
import studio_visitor as sv

with tempfile.TemporaryDirectory() as tmp:
    v = sv.StudioVisitor(tmp, timeout=5.0)
    now = 1000.0

    # 1. Missing file fails open to absent
    assert not v.poll(now) and not v.ready_to_greet

    # 2. Entry mid-sentence waits until clip boundary
    v.path.write_text(f'present {now}\n')
    assert v.poll(now + 0.5)
    assert not v.on_clip_playing('couple')   # Do NOT interrupt mid-sentence!
    assert v.on_clip_boundary()              # Finish sentence -> music-only + ready!
    assert v.ready_to_greet
    v.write_status()
    assert v.out_path.read_text().strip() == 'ready'

    # 3. Entry during music allows immediate greeting
    v.ready_to_greet = False
    assert v.on_clip_playing('music')
    assert v.ready_to_greet

    # 4. Stale heartbeat (>5s) fails open to absent
    assert not v.poll(now + 5.1)
    assert not v.ready_to_greet
    assert not v.on_clip_boundary()

    # 5. Explicit absent clears immediately without error
    v.path.write_text(f'present {now}\n')
    assert v.poll(now + 1.0)
    v.path.write_text(f'absent {now + 1.5}\n')
    assert not v.poll(now + 1.6)
    assert not v.ready_to_greet
    v.write_status()
    assert v.out_path.read_text().strip() == 'idle'

    # 6. Malformed signal fails open safely
    v.path.write_text('garbage\n')
    assert not v.poll(now + 2.0)

print('PASS studio_visitor: mid-sentence wait, music entry, boundary music-only, stale timeout, absent, malformed')
