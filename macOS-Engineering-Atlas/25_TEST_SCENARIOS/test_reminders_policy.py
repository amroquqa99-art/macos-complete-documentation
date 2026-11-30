"""Independent candidate hierarchy and occurrence policy, not macOS runtime."""
import unittest


def descendants(parents, root):
    if root not in parents:
        raise ValueError("unknown task")
    for node in parents:
        seen = set()
        current = node
        while current is not None:
            if current in seen or current not in parents:
                raise ValueError("invalid hierarchy")
            seen.add(current)
            current = parents[current]
    result = {root}
    while True:
        expanded = result | {node for node, parent in parents.items()
                             if parent in result}
        if expanded == result:
            return frozenset(result)
        result = expanded


def convert_to_smart(parents, *, shared, default, confirmed):
    if shared or default or confirmed is not True:
        raise ValueError("conversion not permitted")
    for node in parents:
        descendants(parents, node)
    return dict.fromkeys(parents, None)


def may_complete(occurrence, active_occurrence):
    return active_occurrence is not None and occurrence == active_occurrence


class RemindersPolicy(unittest.TestCase):
    def test_cascade(self):
        tasks = {"a": None, "b": "a", "c": "b", "d": None}
        self.assertEqual(descendants(tasks, "a"), {"a", "b", "c"})

    def test_invalid_hierarchy(self):
        for tasks in ({"a": "a"}, {"a": "b"}, {"a": "b", "b": "a"}):
            with self.subTest(tasks=tasks), self.assertRaises(ValueError):
                descendants(tasks, "a")

    def test_conversion_flattens_copy(self):
        tasks = {"a": None, "b": "a"}
        self.assertEqual(convert_to_smart(tasks, shared=False, default=False,
                                         confirmed=True), {"a": None, "b": None})
        self.assertEqual(tasks["b"], "a")

    def test_restricted_conversion(self):
        args = dict(shared=False, default=False, confirmed=True)
        for override in ({"shared": True}, {"default": True}, {"confirmed": False}):
            with self.subTest(override=override), self.assertRaises(ValueError):
                convert_to_smart({"a": None}, **(args | override))

    def test_only_active_occurrence(self):
        self.assertTrue(may_complete("current", "current"))
        self.assertFalse(may_complete("future", "current"))
        self.assertFalse(may_complete(None, None))


if __name__ == "__main__":
    unittest.main()
