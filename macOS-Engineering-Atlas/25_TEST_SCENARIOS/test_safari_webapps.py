"""Candidate Linux policy model; not Safari implementation or sandbox validation."""
import unittest


def webapp_storage(app_id):
    if not isinstance(app_id, str) or not app_id.strip():
        raise ValueError("explicit app identity required")
    return ("webapp", app_id)


def may_run_extension(*, enabled, private, private_allowed, site_permission):
    if any(type(x) is not bool for x in (enabled, private, private_allowed)):
        return False
    return enabled and (not private or private_allowed) and site_permission == "allow"


def described_capabilities_allowed(requested):
    # Candidate restricted API surface, not an Apple API inventory.
    allowed = {"local_page_dom", "local_timer", "tab_management"}
    return set(requested).issubset(allowed)


def clear_download_entry(entries, entry_id):
    return {key: value for key, value in entries.items() if key != entry_id}


class SafariWebAppPolicy(unittest.TestCase):
    def test_distinct_app_storage(self):
        self.assertNotEqual(webapp_storage("one"), webapp_storage("two"))
        self.assertNotEqual(webapp_storage("one"), ("browser", "one"))
        with self.assertRaises(ValueError):
            webapp_storage("")

    def test_private_default(self):
        args = dict(enabled=True, private=True, private_allowed=False,
                    site_permission="allow")
        self.assertFalse(may_run_extension(**args))
        self.assertTrue(may_run_extension(**(args | {"private_allowed": True})))

    def test_site_permission_and_unknown_state(self):
        args = dict(enabled=True, private=False, private_allowed=False,
                    site_permission="allow")
        self.assertTrue(may_run_extension(**args))
        for permission in ("deny", "ask", None):
            self.assertFalse(may_run_extension(**(args | {"site_permission": permission})))
        self.assertFalse(may_run_extension(**(args | {"private": None})))

    def test_generated_extension_restrictions(self):
        self.assertTrue(described_capabilities_allowed({"local_timer"}))
        for capability in ("network", "external_service", "filesystem", "unknown"):
            self.assertFalse(described_capabilities_allowed({"local_timer", capability}))

    def test_clear_download_metadata_only(self):
        entries = {"a": "/synthetic/a", "b": "/synthetic/b"}
        self.assertEqual(clear_download_entry(entries, "a"), {"b": "/synthetic/b"})
        self.assertIn("a", entries)


if __name__ == "__main__":
    unittest.main()
