"""Independent list/snapshot policy, not Apple implementation."""
import unittest


def columns(section_ids, tasks):
    section_ids = tuple(section_ids)
    if None in section_ids or len(set(section_ids)) != len(section_ids):
        raise ValueError("invalid section identity")
    result = {key: [] for key in section_ids}
    for task_id, section_id in tasks.items():
        if section_id is not None and section_id not in result:
            raise ValueError("unknown section")
        result.setdefault(section_id, []).append(task_id)
    if not result:
        result[None] = []
    return result


def delete_section(tasks, section_id, confirmed):
    if section_id is None or confirmed is not True:
        raise ValueError("explicit section and confirmation required")
    return {key: value for key, value in tasks.items() if value != section_id}


def shared_snapshot(task, *, include=frozenset()):
    allowed = {"title", "completed", "date", "time", "tags", "location"}
    if not set(include).issubset(allowed):
        raise ValueError("unknown export field")
    return {key: value for key, value in task.items()
            if key in {"title", "completed"} | set(include)}


class RemindersLists(unittest.TestCase):
    def test_columns_and_others(self):
        self.assertEqual(columns(["s"], {"a": "s", "b": None}),
                         {"s": ["a"], None: ["b"]})
        self.assertEqual(columns([], {}), {None: []})

    def test_unknown_section(self):
        with self.assertRaises(ValueError):
            columns(["s"], {"a": "unknown"})

    def test_delete_requires_confirmation(self):
        tasks = {"a": "s", "b": None, "c": "other"}
        with self.assertRaises(ValueError):
            delete_section(tasks, "s", False)
        self.assertEqual(delete_section(tasks, "s", True),
                         {"b": None, "c": "other"})
        self.assertIn("a", tasks)

    def test_snapshot_minimization(self):
        task = {"title": "sample", "date": "2030-01-01",
                "location": "synthetic", "image": b"image"}
        self.assertEqual(shared_snapshot(task), {"title": "sample"})
        self.assertEqual(shared_snapshot(task, include={"date"}),
                         {"title": "sample", "date": "2030-01-01"})

    def test_unknown_export_field(self):
        with self.assertRaises(ValueError):
            shared_snapshot({"image": b"image"}, include={"image"})


if __name__ == "__main__":
    unittest.main()
