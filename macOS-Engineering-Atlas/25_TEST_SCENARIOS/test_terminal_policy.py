"""Independent candidate policy model; not Apple runtime evidence."""
import unittest


def should_close(exit_policy, exit_code):
    if exit_policy not in {"always", "clean", "never"}:
        raise ValueError("unknown exit policy")
    if exit_policy == "always":
        return exit_code is not None
    if exit_policy == "clean":
        return type(exit_code) is int and exit_code == 0
    return False


def requires_confirmation(policy, process_names, exceptions, *, complete):
    if policy not in {"always", "never", "exceptions"}:
        raise ValueError("unknown confirmation policy")
    if policy == "always":
        return True
    # Candidate fail-closed behavior when process enumeration is incomplete.
    if complete is not True:
        return True
    if policy == "never":
        return False
    return any(name not in exceptions for name in process_names)


def may_restore_command(*, trusted_profile, explicit_approval, known_command):
    return all(x is True for x in
               (trusted_profile, explicit_approval, known_command))


class TerminalPolicy(unittest.TestCase):
    def test_exit_policies(self):
        self.assertTrue(should_close("always", 1))
        self.assertTrue(should_close("clean", 0))
        self.assertFalse(should_close("clean", 1))
        self.assertFalse(should_close("never", 0))

    def test_unknown_exit_is_not_clean(self):
        for value in (None, False, -9):
            self.assertFalse(should_close("clean", value))
        self.assertFalse(should_close("always", None))

    def test_close_confirmation(self):
        self.assertTrue(requires_confirmation("always", (), (), complete=True))
        self.assertFalse(requires_confirmation("never", ("worker",), (), complete=True))
        self.assertFalse(requires_confirmation("exceptions", ("shell",), ("shell",), complete=True))
        self.assertTrue(requires_confirmation("exceptions", ("shell", "worker"), ("shell",), complete=True))

    def test_incomplete_process_inventory(self):
        for mode in ("always", "never", "exceptions"):
            self.assertTrue(requires_confirmation(mode, (), (), complete=False))

    def test_restore_requires_all_explicit_gates(self):
        args = dict(trusted_profile=True, explicit_approval=True, known_command=True)
        self.assertTrue(may_restore_command(**args))
        for key in args:
            for denied in (False, None, 1):
                self.assertFalse(may_restore_command(**(args | {key: denied})))

    def test_invalid_policy(self):
        with self.assertRaises(ValueError):
            should_close("unknown", 0)
        with self.assertRaises(ValueError):
            requires_confirmation("unknown", (), (), complete=True)


if __name__ == "__main__":
    unittest.main()
