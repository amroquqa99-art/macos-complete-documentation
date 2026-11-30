"""Independent group and poll policy; not Apple runtime."""
from dataclasses import dataclass
import unittest


def group_mutation_allowed(other_count, action):
    if type(other_count) is not int or other_count < 0:
        return False
    if action == "add":
        return other_count >= 2
    if action in {"remove", "leave"}:
        return other_count >= 3
    return False


def receipts_enabled(global_default, override):
    if type(override) is bool:
        return override
    return override is None and global_default is True


def toggle_vote(choices, votes, option):
    if option not in choices or not set(votes).issubset(choices):
        raise ValueError("invalid option")
    return frozenset(votes) ^ {option}


def add_choice(choices, option):
    if not option or option in choices or len(choices) >= 12:
        raise ValueError("invalid choice or limit reached")
    return tuple(choices) + (option,)


@dataclass(frozen=True)
class SenderPolicy:
    blocked: bool = False
    muted: bool = False
    reported: bool = False

    def report(self):
        from dataclasses import replace
        return replace(self, reported=True)


class MessagesInteractionPolicy(unittest.TestCase):
    def test_group_threshold(self):
        for action in ("remove", "leave"):
            self.assertFalse(group_mutation_allowed(2, action))
            self.assertTrue(group_mutation_allowed(3, action))
        self.assertFalse(group_mutation_allowed(1, "add"))
        self.assertTrue(group_mutation_allowed(2, "add"))
        self.assertFalse(group_mutation_allowed(True, "remove"))

    def test_receipt_override(self):
        self.assertTrue(receipts_enabled(False, True))
        self.assertFalse(receipts_enabled(True, False))
        self.assertTrue(receipts_enabled(True, None))
        self.assertFalse(receipts_enabled(False, None))
        self.assertFalse(receipts_enabled(True, "unknown"))

    def test_poll_multiple_votes_and_toggle(self):
        choices = ("a", "b")
        votes = toggle_vote(choices, set(), "a")
        votes = toggle_vote(choices, votes, "b")
        self.assertEqual(votes, {"a", "b"})
        self.assertEqual(toggle_vote(choices, votes, "a"), {"b"})
        with self.assertRaises(ValueError):
            toggle_vote(choices, votes, "c")

    def test_poll_limit_and_no_automatic_vote(self):
        choices = tuple(str(i) for i in range(11))
        votes = frozenset({"0"})
        expanded = add_choice(choices, "11")
        self.assertEqual(len(expanded), 12)
        self.assertNotIn("11", votes)
        with self.assertRaises(ValueError):
            add_choice(expanded, "12")

    def test_report_not_block_or_mute(self):
        sender = SenderPolicy().report()
        self.assertTrue(sender.reported)
        self.assertFalse(sender.blocked)
        self.assertFalse(sender.muted)


if __name__ == "__main__":
    unittest.main()
