import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("finder_policy", ROOT / "26_INTERACTIVE_EXAMPLES/finder_policy.py")
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

class FinderPolicyTests(unittest.TestCase):
    def test_repeat_header(self):
        self.assertEqual(model.header_click("name", False, "name"), ("name", True))
        self.assertEqual(model.header_click("name", True, "name"), ("name", False))

    def test_new_header_candidate_default(self):
        self.assertEqual(model.header_click("name", True, "size"), ("size", False))

    def test_query_is_nonmutating(self):
        items = ["a.pdf", "b.txt"]
        self.assertEqual(model.query_members(items, lambda x: x.endswith(".pdf")), ("a.pdf",))
        self.assertEqual(items, ["a.pdf", "b.txt"])
        items.append("c.pdf")
        self.assertEqual(model.query_members(items, lambda x: x.endswith(".pdf")), ("a.pdf", "c.pdf"))

    def test_affix(self):
        self.assertEqual(model.plan_affix(["a", "b"], "x"), ("xa", "xb"))
        self.assertEqual(model.plan_affix(["a"], "x", False), ("ax",))

    def test_reject_duplicate_and_invalid(self):
        for names, text in [(["a", "a"], "x"), (["a"], ":"), (["a"], "/")]:
            with self.assertRaises(ValueError):
                model.plan_affix(names, text)
