import json
import unittest
from dataclasses import asdict

from frank_schedule import FrankState


class FrankTests(unittest.TestCase):
    def test_tribute(self):
        for history, expected in [((), 'intro'), ((True, False), 'intro'),
                                  ((False, False), 'intro'),
                                  ((True, True), 'regular')]:
            with self.subTest(history=history):
                s = FrankState()
                if history:
                    s.finish('call', aired=history[0], heard=history[1])
                s.start_rangers()
                self.assertFalse(s.learn_news())
                for cue in ('dealer', 'other_requests', 'miss_him'):
                    self.assertEqual(s.next_story(), cue)
                    s.finish(cue, aired=True, heard=False)
                    s.finish(cue, aired=True, heard=False)
                    s = FrankState(**json.loads(json.dumps(asdict(s))))
                    s.start_rangers()
                self.assertIsNone(s.next_story())
                self.assertTrue(s.learn_news())
                self.assertEqual(s.next_story(), 'tribute_' + expected)
                s.finish(s.next_story(), aired=True, heard=True)
                self.assertIsNone(s.next_story())

    def test_skipped_and_stale(self):
        s = FrankState()
        s.finish('call', aired=False, heard=True)
        queued = s.next_story()
        s.start_rangers()
        s.finish(queued, aired=True, heard=True)
        s.finish('dealer', aired=False, heard=False)
        self.assertEqual(s, FrankState(dead=True))

    def test_restore_save(self):
        s = FrankState()
        before = asdict(s)
        s.finish('call', aired=True, heard=True)
        s.finish('call', aired=True, heard=False)
        self.assertTrue(s.heard_call)
        s.start_rangers()
        self.assertEqual(FrankState(**before), FrankState())

    def test_early_private_playback(self):
        s = FrankState()
        self.assertFalse(s.collect_tape())
        s.start_rangers()
        queued = s.next_story()
        self.assertFalse(s.deliver_tape())
        self.assertTrue(s.collect_tape())
        self.assertFalse(s.collect_tape())
        self.assertFalse(s.play_for_mercers())
        self.assertTrue(s.deliver_tape())
        s = FrankState(**json.loads(json.dumps(asdict(s))))
        self.assertFalse(s.informed)
        self.assertTrue(s.play_for_mercers())
        s.finish(queued, aired=True, heard=True)
        self.assertEqual(s.updates, 0)
        self.assertEqual(s.next_story(), 'tribute_intro')
        self.assertFalse(s.play_for_mercers())

    def test_late_tape_does_not_repeat_tribute(self):
        s = FrankState(dead=True, updates=3, heard_call=True)
        self.assertTrue(s.learn_news())
        s.finish('tribute_regular', aired=True, heard=True)
        self.assertTrue(s.collect_tape())
        self.assertTrue(s.deliver_tape())
        self.assertTrue(s.play_for_mercers())
        self.assertFalse(s.learn_news())
        self.assertIsNone(s.next_story())
