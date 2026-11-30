"""Independent capability and restore policy, not Apple implementation."""
import unittest


def can_edit(kind, permission):
    return kind in {"local", "shared"} and permission in {"owner", "write"}


def restore_plan(existing, incoming, confirmed=False, backup_verified=False):
    if confirmed is not True or backup_verified is not True:
        raise ValueError("confirmation and verified backup required")
    return {"remove": tuple(existing), "replace": tuple(incoming)}


class CalendarSharingPolicy(unittest.TestCase):
    def test_subscription_read_only(self):
        self.assertFalse(can_edit("subscription", "owner"))

    def test_shared_permissions(self):
        self.assertTrue(can_edit("shared", "write"))
        self.assertFalse(can_edit("shared", "read"))
        self.assertFalse(can_edit("unknown", "owner"))

    def test_restore_requires_both(self):
        for confirmed, backup in [(False, False), (True, False), (False, True)]:
            with self.assertRaises(ValueError):
                restore_plan(["old"], ["new"], confirmed, backup)

    def test_restore_preview(self):
        old = ["old"]
        self.assertEqual(restore_plan(old, ["new"], True, True),
                         {"remove": ("old",), "replace": ("new",)})
        self.assertEqual(old, ["old"])


if __name__ == "__main__":
    unittest.main()
