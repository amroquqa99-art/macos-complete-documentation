"""Independent session routing policy, not an implementation of Safari or WebKit."""
from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class Session:
    profile: str
    private: bool
    tab: str

    def __post_init__(self):
        if not self.profile or not self.tab or type(self.private) is not bool:
            raise ValueError("explicit profile, tab and privacy mode required")

    @property
    def storage_key(self):
        # Independently initiated private tabs only; popup rules are not modeled.
        return ("ephemeral", self.profile, self.tab) if self.private else (
            "persistent", self.profile)

    @property
    def may_persist_navigation(self):
        return not self.private

    @property
    def may_sync_navigation(self):
        return not self.private


def shared_tab_write(*, authenticated, member, private):
    return authenticated is True and member is True and private is False


class SafariSessionPolicy(unittest.TestCase):
    def test_persistent_profile_partition(self):
        self.assertEqual(Session("a", False, "1").storage_key,
                         Session("a", False, "2").storage_key)
        self.assertNotEqual(Session("a", False, "1").storage_key,
                            Session("b", False, "1").storage_key)

    def test_private_tab_partition(self):
        self.assertNotEqual(Session("a", True, "1").storage_key,
                            Session("a", True, "2").storage_key)
        self.assertNotEqual(Session("a", True, "1").storage_key,
                            Session("a", False, "1").storage_key)

    def test_private_not_persisted_or_synced(self):
        session = Session("a", True, "1")
        self.assertFalse(session.may_persist_navigation)
        self.assertFalse(session.may_sync_navigation)

    def test_private_mode_explicit(self):
        with self.assertRaises(ValueError):
            Session("a", None, "1")

    def test_shared_group_mutation_gate(self):
        self.assertTrue(shared_tab_write(authenticated=True, member=True, private=False))
        for key in ("authenticated", "member"):
            args = dict(authenticated=True, member=True, private=False)
            args[key] = False
            self.assertFalse(shared_tab_write(**args))
        self.assertFalse(shared_tab_write(authenticated=True, member=True, private=True))
        self.assertFalse(shared_tab_write(authenticated=True, member=True, private=None))


if __name__ == "__main__":
    unittest.main()
