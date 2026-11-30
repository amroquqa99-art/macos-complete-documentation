"""Candidate call authorization model, not Apple runtime tests."""
from dataclasses import dataclass, replace
import unittest


def moderator_allowed(*, creator, apple_device, elapsed_seconds):
    if creator is True:
        return True
    return (apple_device is True
            and type(elapsed_seconds) in (int, float)
            and elapsed_seconds >= 30)


def remove_allowed(*, moderator, target_elapsed_seconds):
    return (moderator is True and type(target_elapsed_seconds) in (int, float)
            and 0 <= target_elapsed_seconds <= 30)


@dataclass(frozen=True)
class Capture:
    active: bool = False
    sharing: bool = False
    control: bool = False

    def grant(self, *, one_to_one, compatible, consent):
        return replace(self, control=(self.active and self.sharing
                       and one_to_one is True and compatible is True
                       and consent is True))

    def stop_sharing(self):
        return replace(self, sharing=False, control=False)

    def end(self):
        return Capture()


def shareplay_allowed(*, compatible, entitled, enabled):
    return compatible is True and entitled is True and enabled is True


class FaceTimePolicy(unittest.TestCase):
    def test_moderation_boundaries(self):
        self.assertTrue(moderator_allowed(creator=True, apple_device=False, elapsed_seconds=0))
        self.assertFalse(moderator_allowed(creator=False, apple_device=True, elapsed_seconds=29))
        self.assertTrue(moderator_allowed(creator=False, apple_device=True, elapsed_seconds=30))
        self.assertFalse(moderator_allowed(creator=False, apple_device=False, elapsed_seconds=60))

    def test_remove_window(self):
        for seconds in (0, 30):
            self.assertTrue(remove_allowed(moderator=True, target_elapsed_seconds=seconds))
        for seconds in (-1, 31, None):
            self.assertFalse(remove_allowed(moderator=True, target_elapsed_seconds=seconds))
        self.assertFalse(remove_allowed(moderator=False, target_elapsed_seconds=1))

    def test_capture_consent(self):
        c = Capture(active=True, sharing=True)
        self.assertFalse(c.grant(one_to_one=True, compatible=True, consent=False).control)
        self.assertFalse(c.grant(one_to_one=False, compatible=True, consent=True).control)
        self.assertTrue(c.grant(one_to_one=True, compatible=True, consent=True).control)
        self.assertFalse(Capture().grant(one_to_one=True, compatible=True, consent=True).control)

    def test_revocation(self):
        c = Capture(active=True, sharing=True, control=True)
        self.assertFalse(c.stop_sharing().control)
        self.assertFalse(c.stop_sharing().sharing)
        self.assertEqual(c.end(), Capture())

    def test_entitlement_gate(self):
        self.assertTrue(shareplay_allowed(compatible=True, entitled=True, enabled=True))
        self.assertFalse(shareplay_allowed(compatible=True, entitled=False, enabled=True))
        self.assertFalse(shareplay_allowed(compatible=False, entitled=True, enabled=True))
        self.assertFalse(shareplay_allowed(compatible=True, entitled=True, enabled=None))


if __name__ == "__main__":
    unittest.main()
