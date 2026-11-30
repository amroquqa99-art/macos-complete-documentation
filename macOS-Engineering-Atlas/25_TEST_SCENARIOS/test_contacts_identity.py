"""Candidate Contacts policy; no Apple runtime or account connection."""
import unittest


def link_projection(cards):
    keys = tuple(cards)
    if len(keys) < 2 or len({account for account, _ in keys}) != len(keys):
        raise ValueError("explicit distinct account identities required")
    return keys


def remove_account(cards, account):
    return tuple(key for key in cards if key[0] != account)


def allow_archive_replace(*, confirmed, backup_verified):
    return confirmed is True and backup_verified is True


def membership_plan(kind, *, remove_card=False, confirmed=False):
    if kind == "smart":
        return "edit_query"
    if kind != "ordinary":
        raise ValueError("unknown list type")
    if remove_card is True:
        return "delete_card" if confirmed is True else "cancel"
    return "remove_membership"


def export_fields(fields, *, notes, photos, private_allowed=None):
    result = dict(fields)
    if notes is not True:
        result.pop("NOTE", None)
    if photos is not True:
        result.pop("PHOTO", None)
    if private_allowed is not None:
        result = {key: value for key, value in result.items()
                  if key in private_allowed}
    return result


class ContactsIdentityPolicy(unittest.TestCase):
    def test_link_preserves_account_identity(self):
        cards = (("a", "1"), ("b", "1"))
        self.assertEqual(link_projection(cards), cards)
        self.assertEqual(remove_account(cards, "a"), (("b", "1"),))
        with self.assertRaises(ValueError):
            link_projection((("a", "1"), ("a", "2")))

    def test_archive_replace_requires_both_gates(self):
        for confirmed in (True, False, None):
            for backup in (True, False, None):
                self.assertEqual(allow_archive_replace(
                    confirmed=confirmed, backup_verified=backup),
                    confirmed is True and backup is True)

    def test_membership_separate_from_delete(self):
        self.assertEqual(membership_plan("ordinary"), "remove_membership")
        self.assertEqual(membership_plan("ordinary", remove_card=True), "cancel")
        self.assertEqual(membership_plan("ordinary", remove_card=True,
                                         confirmed=True), "delete_card")
        self.assertEqual(membership_plan("smart"), "edit_query")

    def test_private_export_before_serialization(self):
        fields = {"FN": "Synthetic", "NOTE": "private", "PHOTO": "synthetic",
                  "TEL": "example"}
        self.assertEqual(export_fields(fields, notes=False, photos=False,
                                       private_allowed={"FN", "NOTE"}), {"FN": "Synthetic"})
        self.assertIn("NOTE", fields)
        self.assertIn("PHOTO", fields)

    def test_export_permissions_fail_closed(self):
        self.assertEqual(export_fields({"NOTE": "x", "PHOTO": "y"},
                                       notes=None, photos=None), {})


if __name__ == "__main__":
    unittest.main()
