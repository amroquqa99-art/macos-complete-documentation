"""Independent checklist and result-display policy, not macOS observation."""
import unittest


def toggle_all(states):
    states = tuple(states)
    if any(type(x) is not bool for x in states):
        raise ValueError("invalid completion state")
    return tuple(not all(states) for _ in states)


def sorted_items(items, enabled):
    """Stable partition is a candidate policy; Apple tie order is unknown."""
    items = tuple(items)
    if any(type(done) is not bool for _, done in items):
        raise ValueError("invalid completion state")
    return tuple(sorted(items, key=lambda item: item[1])) if enabled else items


def result_display(title, snippet, *, locked):
    if type(locked) is not bool:
        raise ValueError("unknown lock status")
    return {"title": title} if locked else {"title": title, "snippet": snippet}


class NotesEditorPolicy(unittest.TestCase):
    def test_check_all_mixed(self):
        self.assertEqual(toggle_all([True, False]), (True, True))

    def test_clear_all(self):
        self.assertEqual(toggle_all([True, True]), (False, False))
        self.assertEqual(toggle_all([]), ())

    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            toggle_all([None])

    def test_stable_partition(self):
        items = [("a", True), ("b", False), ("c", True), ("d", False)]
        self.assertEqual(sorted_items(items, True),
                         (("b", False), ("d", False), ("a", True), ("c", True)))
        self.assertEqual(sorted_items(items, False), tuple(items))

    def test_locked_result(self):
        self.assertEqual(result_display("title", "secret", locked=True), {"title": "title"})

    def test_unlocked_result(self):
        self.assertEqual(result_display("title", "text", locked=False)["snippet"], "text")

    def test_unknown_lock_status(self):
        with self.assertRaises(ValueError):
            result_display("title", "secret", locked=None)


if __name__ == "__main__":
    unittest.main()
