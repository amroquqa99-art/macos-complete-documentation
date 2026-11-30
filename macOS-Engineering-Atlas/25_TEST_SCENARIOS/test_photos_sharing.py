"""Independent candidate access policy; not Apple Photos or cloud enforcement."""
from datetime import timedelta
import unittest


def forced_copy_scope(duration):
    if not isinstance(duration, timedelta) or duration < timedelta(0):
        raise ValueError("explicit nonnegative membership duration required")
    if duration == timedelta(days=7):
        return "unresolved"
    return "all" if duration > timedelta(days=7) else "contributed"


def voluntary_copy_scope(choice):
    if choice not in {"all", "contributed"}:
        raise ValueError("explicit departure choice required")
    return choice


def may_permanently_delete(*, participant, contributor, actor_id):
    return (participant is True and isinstance(contributor, str)
            and bool(contributor) and actor_id == contributor)


def may_add_shared_asset(*, participant, quota_available):
    return participant is True and quota_available is True


def album_capability(role, action):
    # Candidate least-privilege policy, not an exhaustive Apple role matrix.
    rights = {
        "view_comment": {"view", "comment"},
        "add": {"view", "comment", "add"},
        "manage": {"view", "comment", "add", "manage"},
    }
    return action in rights.get(role, set())


class PhotosSharingPolicy(unittest.TestCase):
    def test_forced_copy_boundary(self):
        self.assertEqual(forced_copy_scope(timedelta(days=6)), "contributed")
        self.assertEqual(forced_copy_scope(timedelta(days=8)), "all")
        self.assertEqual(forced_copy_scope(timedelta(days=7)), "unresolved")
        with self.assertRaises(ValueError):
            forced_copy_scope(timedelta(seconds=-1))

    def test_voluntary_choice_distinct(self):
        self.assertEqual(voluntary_copy_scope("all"), "all")
        self.assertEqual(voluntary_copy_scope("contributed"), "contributed")
        with self.assertRaises(ValueError):
            voluntary_copy_scope(None)

    def test_only_contributor_can_permanently_delete(self):
        self.assertTrue(may_permanently_delete(participant=True,
                                               contributor="a", actor_id="a"))
        self.assertFalse(may_permanently_delete(participant=True,
                                                contributor="a", actor_id="b"))
        self.assertFalse(may_permanently_delete(participant=False,
                                                contributor="a", actor_id="a"))
        self.assertFalse(may_permanently_delete(participant=True,
                                                contributor=None, actor_id=None))

    def test_quota_gate(self):
        self.assertTrue(may_add_shared_asset(participant=True, quota_available=True))
        self.assertFalse(may_add_shared_asset(participant=True, quota_available=False))
        self.assertFalse(may_add_shared_asset(participant=True, quota_available=None))

    def test_album_roles(self):
        self.assertTrue(album_capability("view_comment", "comment"))
        self.assertFalse(album_capability("view_comment", "add"))
        self.assertTrue(album_capability("add", "add"))
        self.assertFalse(album_capability("add", "manage"))
        self.assertTrue(album_capability("manage", "manage"))
        self.assertFalse(album_capability("unknown", "view"))
        self.assertFalse(album_capability("manage", "unknown"))


if __name__ == "__main__":
    unittest.main()
