"""Independent safety/state policy examples; no Apple runtime equivalence."""
from dataclasses import dataclass
import unittest

@dataclass(frozen=True)
class Target:
    identity: str
    generation: int

def allow_mutation(selected, current, *, authorized, confirmed):
    return (isinstance(selected, Target) and isinstance(current, Target)
            and bool(selected.identity) and selected == current
            and authorized is True and confirmed is True)

def repair_order(tree):
    """Candidate child-before-parent traversal; reject shared/cyclic identity."""
    seen, result = set(), []
    def walk(node):
        identity, children = node
        if not identity or identity in seen:
            raise ValueError("invalid or repeated storage identity")
        seen.add(identity)
        for child in children:
            walk(child)
        result.append(identity)
    walk(tree)
    return tuple(result)

def select_logs(records, *, scope, include, exclude, authorized):
    if authorized is not True:
        raise PermissionError("log scope denied")
    if not scope:
        raise ValueError("explicit scope required")
    fields = {"process", "severity", "message"}
    if not set(include).union(exclude) <= fields:
        raise ValueError("unknown filter")
    return tuple(r for r in records if r.get("scope") == scope
                 and all(k in r and r[k] == val for k, val in include.items())
                 and all(k in r and r[k] != val for k, val in exclude.items()))

class UtilityPolicy(unittest.TestCase):
    def test_target_revalidation(self):
        a = Target("device", 1)
        self.assertTrue(allow_mutation(a, a, authorized=True, confirmed=True))
        for b in (Target("device", 2), Target("other", 1), None):
            self.assertFalse(allow_mutation(a, b, authorized=True, confirmed=True))

    def test_confirmation_and_auth_independent(self):
        a = Target("process", 1)
        for denied in (False, None, 1):
            self.assertFalse(allow_mutation(a, a, authorized=denied, confirmed=True))
            self.assertFalse(allow_mutation(a, a, authorized=True, confirmed=denied))

    def test_repair_child_first(self):
        tree = ("disk", (("container", (("group", (("data", ()), ("system", ()))),)),))
        self.assertEqual(repair_order(tree), ("data", "system", "group", "container", "disk"))

    def test_repeated_storage_identity_rejected(self):
        with self.assertRaises(ValueError):
            repair_order(("disk", (("a", ()), ("a", ()))))

    def test_log_scope_and_filters(self):
        a = dict(scope="A", process="demo", severity="error")
        b = dict(scope="B", process="demo", severity="error")
        c = dict(scope="A", process="demo", severity="debug")
        d = dict(scope="A", process="demo")
        self.assertEqual(select_logs((a,b,c,d), scope="A", include={"process":"demo"},
                                     exclude={"severity":"debug"}, authorized=True), (a,))

    def test_log_denial_unknown_field(self):
        with self.assertRaises(PermissionError):
            select_logs((), scope="A", include={}, exclude={}, authorized=False)
        with self.assertRaises(ValueError):
            select_logs((), scope="A", include={"unknown":"x"}, exclude={}, authorized=True)

if __name__ == "__main__":
    unittest.main()
