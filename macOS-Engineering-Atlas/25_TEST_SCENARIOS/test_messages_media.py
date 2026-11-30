"""Independent candidate policies; not Apple runtime verification."""
from dataclasses import dataclass, replace
import unittest


@dataclass(frozen=True)
class Background:
    shared: str | None
    display: bool = True

    def disable_local(self):
        return replace(self, display=False)

    def remove_shared(self, *, confirmed):
        return replace(self, shared=None) if confirmed is True else self

    def visible(self):
        return self.shared if self.display else None


def location_access(*, mode, consent, permission, expired=False, revoked=False):
    if consent is not True or permission is not True:
        return "denied"
    if mode == "snapshot":
        return "static"
    if mode == "live" and expired is False and revoked is False:
        return "live"
    return "denied"


@dataclass(frozen=True)
class Project:
    authorized: frozenset
    hidden: bool = False

    def hide(self):
        return replace(self, hidden=True)

    def may_open(self, actor):
        return actor in self.authorized


def search_visible(results, authorized_conversations):
    return tuple(item for item in results if item[0] in authorized_conversations)


def presentation(*, compatible, text, effect):
    return (text, effect if compatible is True else None)


class MessagesMediaPolicy(unittest.TestCase):
    def test_local_background_preference_preserves_shared_state(self):
        bg = Background("sky")
        self.assertIsNone(bg.disable_local().visible())
        self.assertEqual(bg.disable_local().shared, "sky")
        self.assertEqual(bg.remove_shared(confirmed=False), bg)
        self.assertIsNone(bg.remove_shared(confirmed=True).shared)

    def test_location_requires_consent_and_permission(self):
        for consent, permission in ((False, True), (True, False), (None, True)):
            self.assertEqual(location_access(mode="live", consent=consent,
                                             permission=permission), "denied")
        self.assertEqual(location_access(mode="request", consent=True,
                                         permission=True), "denied")

    def test_location_grant_expiry_and_modes(self):
        args = dict(consent=True, permission=True)
        self.assertEqual(location_access(mode="snapshot", **args), "static")
        self.assertEqual(location_access(mode="live", **args), "live")
        self.assertEqual(location_access(mode="live", expired=True, **args), "denied")
        self.assertEqual(location_access(mode="live", revoked=True, **args), "denied")

    def test_hiding_project_does_not_change_access(self):
        project = Project(frozenset({"a"})).hide()
        self.assertTrue(project.hidden)
        self.assertTrue(project.may_open("a"))
        self.assertFalse(project.may_open("b"))

    def test_search_scope_and_legacy_fallback(self):
        self.assertEqual(search_visible((("a", "x"), ("b", "y")), {"a"}),
                         (("a", "x"),))
        self.assertEqual(presentation(compatible=False, text="hi", effect="shake"),
                         ("hi", None))
        self.assertEqual(presentation(compatible=True, text="hi", effect="shake"),
                         ("hi", "shake"))


if __name__ == "__main__":
    unittest.main()
