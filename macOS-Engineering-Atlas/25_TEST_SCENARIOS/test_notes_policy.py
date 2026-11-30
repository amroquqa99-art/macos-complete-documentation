"""Independent policy model, not Apple implementation or cryptography."""
import unittest


def matches(results, mode):
    results = tuple(results)
    if not results or mode not in ("any", "all"):
        raise ValueError("explicit nonempty filter set required")
    if any(type(result) is not bool for result in results):
        raise ValueError("unknown filter result")
    return any(results) if mode == "any" else all(results)


def lock_eligible(*, supported_account, quick=False, shared=False,
                  tagged=False, attachments=()):
    allowed = {"table", "image", "drawing", "scan", "map", "web"}
    return (supported_account is True and not (quick or shared or tagged)
            and set(attachments).issubset(allowed))


def reset_generation(current, existing):
    """Abstract credential generation IDs, not keys or passwords."""
    return current + 1, tuple(existing)


class NotesPolicy(unittest.TestCase):
    def test_any_all(self):
        self.assertTrue(matches([True, False], "any"))
        self.assertFalse(matches([True, False], "all"))
        self.assertTrue(matches([True, True], "all"))

    def test_unknown_filter(self):
        for values, mode in (([], "any"), ([None], "all"), ([True], "unknown")):
            with self.subTest(values=values, mode=mode), self.assertRaises(ValueError):
                matches(values, mode)

    def test_supported_attachments(self):
        self.assertTrue(lock_eligible(supported_account=True,
                                      attachments=("image", "scan", "table")))

    def test_unsupported_attachments(self):
        for kind in ("audio", "video", "pdf", "document", "unknown"):
            with self.subTest(kind=kind):
                self.assertFalse(lock_eligible(supported_account=True, attachments=(kind,)))

    def test_note_restrictions(self):
        for key in ("quick", "shared", "tagged"):
            self.assertFalse(lock_eligible(supported_account=True, **{key: True}))
        self.assertFalse(lock_eligible(supported_account=False))

    def test_reset_does_not_rekey_old_notes(self):
        original = [1, 2, 2]
        new, existing = reset_generation(2, original)
        self.assertEqual(new, 3)
        self.assertEqual(existing, (1, 2, 2))
        self.assertEqual(original, [1, 2, 2])


if __name__ == "__main__":
    unittest.main()
