"""Candidate Linux disclosure policy only; not a PDF sanitizer or macOS observation."""
import unittest

AUDIT_SURFACES = frozenset({
    "page_text", "outlines", "metadata", "attachments",
    "incremental_history", "images", "annotations",
})


def may_release_secure_export(*, operation, new_output, pending_redactions, audit):
    """All required audit surfaces must explicitly report clean."""
    return (
        operation == "secure_redaction"
        and new_output is True
        and pending_redactions is False
        and set(audit) == AUDIT_SURFACES
        and all(result is True for result in audit.values())
    )


class PreviewDisclosurePolicy(unittest.TestCase):
    def setUp(self):
        self.args = dict(
            operation="secure_redaction",
            new_output=True,
            pending_redactions=False,
            audit=dict.fromkeys(AUDIT_SURFACES, True),
        )

    def test_complete_clean_audit(self):
        self.assertTrue(may_release_secure_export(**self.args))

    def test_crop_and_flatten_are_not_redaction(self):
        for operation in ("crop", "flatten"):
            self.assertFalse(may_release_secure_export(**(self.args | {"operation": operation})))

    def test_missing_surface(self):
        for surface in AUDIT_SURFACES:
            with self.subTest(surface=surface):
                audit = self.args["audit"].copy()
                del audit[surface]
                self.assertFalse(may_release_secure_export(**(self.args | {"audit": audit})))

    def test_leak_or_unknown(self):
        for surface in AUDIT_SURFACES:
            for result in (False, None):
                with self.subTest(surface=surface, result=result):
                    audit = self.args["audit"] | {surface: result}
                    self.assertFalse(may_release_secure_export(**(self.args | {"audit": audit})))

    def test_no_in_place_or_pending_release(self):
        self.assertFalse(may_release_secure_export(**(self.args | {"new_output": False})))
        self.assertFalse(may_release_secure_export(**(self.args | {"pending_redactions": True})))

    def test_non_boolean_audit_fails(self):
        audit = self.args["audit"] | {"metadata": "clean"}
        self.assertFalse(may_release_secure_export(**(self.args | {"audit": audit})))


if __name__ == "__main__":
    unittest.main()
