"""Frank's broadcast rules. Supply one state object per loaded game save."""
from dataclasses import dataclass


@dataclass
class FrankState:
    dead: bool = False
    heard_call: bool = False
    updates: int = 0
    informed: bool = False
    tribute_played: bool = False
    tape: str = "uncollected"

    def collect_tape(self):
        if not self.dead or self.tape != "uncollected":
            return False
        self.tape = "carried"
        return True

    def deliver_tape(self):
        if self.tape != "carried":
            return False
        self.tape = "delivered"
        return True

    def play_for_mercers(self):
        """Commit private playback once the Mercers hear the message."""
        if self.tape != "delivered":
            return False
        self.tape = "played"
        self.informed = True
        return True

    def start_rangers(self):
        self.dead = True

    def next_story(self):
        """Return eligibility only. Normal programming sets the spacing."""
        if not self.dead:
            return "call"
        if not self.informed and self.updates < 3:
            return ("dealer", "other_requests", "miss_him")[self.updates]
        if not self.informed or self.tribute_played:
            return None
        return "tribute_regular" if self.heard_call else "tribute_intro"

    def learn_news(self):
        """Only a separate narrative event can inform the hosts."""
        if not self.dead or self.informed or self.updates < 3:
            return False
        self.informed = True
        return True

    def finish(self, story, *, aired, heard):
        """Commit a completed cue, rejecting stale, skipped or failed cues."""
        if not aired or story is None or story != self.next_story():
            return
        if story == "call":
            self.heard_call |= heard
        elif story.startswith("tribute_"):
            self.tribute_played = True
        else:
            self.updates += 1
