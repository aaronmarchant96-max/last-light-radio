"""Separate visitor-presence handoff for Last Light Island studio.

Never modifies LastLightState.txt (keeps its strict 4-field format intact).
Watches a separate file `LastLightStudio.txt`:
    present|absent <unix_epoch_seconds>

Behavior guarantees:
  1. Missing, unreadable, malformed, or stale (> timeout) file fails OPEN to absent
     so NPC dialogue is never permanently blocked.
  2. When a visitor enters mid-sentence (current clip kind != 'music'), the host
     finishes the current spoken clip completely before ready_to_greet turns True.
  3. At the next clip boundary while the visitor remains present, prefer music-only
     blocks so hosts never double-speak over live studio dialogue.
  4. When the visitor leaves, resume normal rotation without clearing any history.
"""
from pathlib import Path
import time

TIMEOUT = 5.0


class StudioVisitor:
    def __init__(self, state_dir, timeout=TIMEOUT):
        self.path = Path(state_dir) / 'LastLightStudio.txt'
        self.out_path = Path(state_dir) / 'LastLightStudioReady.txt'
        self.timeout = timeout
        self.present = False
        self.ready_to_greet = False

    def poll(self, now=None):
        """Read LastLightStudio.txt; stale or missing fails open to absent."""
        now = time.time() if now is None else now
        try:
            parts = self.path.read_text().split()
            if len(parts) != 2 or parts[0] not in ('present', 'absent'):
                self.present = False
            else:
                ts = float(parts[1])
                self.present = (parts[0] == 'present') and (0.0 <= now - ts < self.timeout)
        except (OSError, ValueError):
            self.present = False
        if not self.present:
            self.ready_to_greet = False
        return self.present

    def on_clip_playing(self, clip_kind):
        """If visitor arrived during music, greeting is ready immediately.
        If visitor arrived mid-sentence, wait until on_clip_boundary()."""
        if not self.present:
            self.ready_to_greet = False
        elif clip_kind == 'music':
            self.ready_to_greet = True
        else:
            # Spoken clip still running — finish sentence first!
            self.ready_to_greet = False
        return self.ready_to_greet

    def on_clip_boundary(self):
        """At a clip boundary, if visitor is still present, mark ready_to_greet and
        return True to request music-only while visitor remains inside."""
        if self.present:
            self.ready_to_greet = True
            return True
        self.ready_to_greet = False
        return False

    def write_status(self):
        tmp = self.out_path.with_suffix('.tmp')
        tmp.write_text('ready\n' if self.ready_to_greet else 'wait\n' if self.present else 'idle\n')
        tmp.replace(self.out_path)
