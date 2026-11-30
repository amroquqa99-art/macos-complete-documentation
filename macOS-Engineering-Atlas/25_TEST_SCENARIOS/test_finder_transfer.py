import unittest


def intent(cross_volume, modifier):
    if modifier == "option-command":
        return "alias"
    if modifier == "option":
        return "copy"
    if cross_volume and modifier == "command":
        return "move"
    if modifier == "none":
        return "copy" if cross_volume else "move"
    return "unknown"


def collision_choices(additional_items, differing_versions):
    # Candidate policy for the documented Option-drag folder workflow only.
    if differing_versions:
        return {"stop", "replace"}
    if additional_items:
        return {"stop", "merge"}
    return {"stop"}  # conservative independent fallback


class TransferPolicy(unittest.TestCase):
    def test_cross_volume(self):
        self.assertEqual(intent(True, "none"), "copy")
        self.assertEqual(intent(True, "command"), "move")

    def test_copy_alias(self):
        for cross in (True, False):
            self.assertEqual(intent(cross, "option"), "copy")
            self.assertEqual(intent(cross, "option-command"), "alias")

    def test_collision(self):
        self.assertIn("merge", collision_choices(True, False))
        self.assertEqual(collision_choices(True, True), {"stop", "replace"})

    def test_unknown(self):
        self.assertEqual(intent(False, "command"), "unknown")
        self.assertEqual(collision_choices(False, False), {"stop"})
