"""Independent candidate edit policy; not Apple's renderer."""
from dataclasses import dataclass, replace
import unittest


@dataclass(frozen=True)
class PhotoVersion:
    source_id: str
    edits: tuple = ()
    compare: bool = False

    def apply(self, operation):
        if not isinstance(operation, str) or not operation:
            raise ValueError("explicit operation required")
        return replace(self, edits=self.edits + (operation,))

    def original_preview(self, held):
        if type(held) is not bool:
            raise ValueError("explicit input state required")
        return replace(self, compare=held)

    def revert(self):
        return replace(self, edits=(), compare=False)


def live_targets(operation):
    if operation in {"retouch", "red_eye", "markup"}:
        return ("still",)
    if operation in {"color", "filter", "crop"}:
        return ("still", "motion")
    raise ValueError("operation scope unknown")


def trim_valid(start, end, key, frame_count):
    if any(type(v) is not int for v in (start, end, key, frame_count)):
        return False
    # Candidate half-open frame range; Apple boundaries are unmeasured.
    return 0 <= start <= key < end <= frame_count


class PhotoEditingPolicy(unittest.TestCase):
    def test_immutable_original_identity(self):
        original = PhotoVersion("synthetic")
        edited = original.apply("color")
        self.assertEqual(edited.source_id, original.source_id)
        self.assertEqual(original.edits, ())

    def test_compare_not_mutating_edits(self):
        edited = PhotoVersion("synthetic").apply("filter")
        self.assertTrue(edited.original_preview(True).compare)
        self.assertEqual(edited.original_preview(True).original_preview(False), edited)

    def test_revert_preserves_source_and_other_version(self):
        first = PhotoVersion("synthetic").apply("color")
        second = first.apply("crop")
        self.assertEqual(second.revert(), PhotoVersion("synthetic"))
        self.assertEqual(first.edits, ("color",))

    def test_live_target_exceptions(self):
        for op in ("retouch", "red_eye", "markup"):
            self.assertEqual(live_targets(op), ("still",))
        self.assertEqual(live_targets("filter"), ("still", "motion"))
        with self.assertRaises(ValueError):
            live_targets("unknown")

    def test_trim_candidate_bounds(self):
        self.assertTrue(trim_valid(0, 10, 9, 10))
        for args in ((0, 10, 10, 10), (3, 2, 2, 10),
                     (-1, 10, 0, 10), (0, 11, 0, 10), (False, 10, 0, 10)):
            self.assertFalse(trim_valid(*args))


if __name__ == "__main__":
    unittest.main()
