"""Independent backup and migration policy examples; no Apple equivalence."""
from dataclasses import dataclass
import unittest

@dataclass(frozen=True)
class Destination:
    identity: str
    generation: int = 0

def advance(destination, *, verified, completed):
    if not isinstance(destination, Destination) or not destination.identity:
        raise ValueError("explicit destination required")
    if verified is True and completed is True:
        return Destination(destination.identity, destination.generation + 1)
    return destination

def may_activate(*, paired, preflight_ok, authorized, verified, collision, choice):
    if not all(x is True for x in (paired, preflight_ok, authorized, verified)):
        return False
    if collision is True:
        return choice in ("rename", "replace")
    if collision is False:
        return choice == "create"
    return False

def safe_relative_path(path):
    """Lexical precheck only; a real backend must prevent symlink traversal."""
    if not isinstance(path, str) or not path or "\x00" in path or "\\" in path:
        return False
    return all(part not in ("", ".", "..") for part in path.split("/"))

class RecoveryPolicy(unittest.TestCase):
    def test_per_destination_cursor(self):
        a, b = Destination("a"), Destination("b")
        self.assertEqual(advance(a, verified=True, completed=True), Destination("a", 1))
        self.assertEqual(b.generation, 0)

    def test_incomplete_backup_no_cursor_advance(self):
        a = Destination("a", 4)
        for bad in (False, None, 1):
            self.assertEqual(advance(a, verified=bad, completed=True), a)
            self.assertEqual(advance(a, verified=True, completed=bad), a)

    def test_collision_requires_explicit_resolution(self):
        args = dict(paired=True, preflight_ok=True, authorized=True, verified=True, collision=True)
        for choice in ("rename", "replace"):
            self.assertTrue(may_activate(**args, choice=choice))
        for choice in ("create", None, "auto"):
            self.assertFalse(may_activate(**args, choice=choice))

    def test_all_activation_gates(self):
        args = dict(paired=True, preflight_ok=True, authorized=True, verified=True, collision=False, choice="create")
        self.assertTrue(may_activate(**args))
        for key in ("paired", "preflight_ok", "authorized", "verified"):
            for bad in (False, None, 1):
                self.assertFalse(may_activate(**(args | {key:bad})))
        self.assertFalse(may_activate(**(args | {"collision":None})))

    def test_lexical_restore_paths(self):
        self.assertTrue(safe_relative_path("Documents/demo.txt"))
        for path in ("", "/etc/passwd", "../escape", "a/../b", "a//b", "a/./b", "a\\b", "a\x00b"):
            self.assertFalse(safe_relative_path(path))

if __name__ == "__main__":
    unittest.main()
