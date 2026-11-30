"""Independent attachment and mailbox policy, not Apple runtime."""
import unittest


def archive_scope(messages, selected_thread, mailbox):
    return tuple(key for key, (thread, box) in messages.items()
                 if thread == selected_thread and box == mailbox)


def may_remove_server_attachment(*, confirmed, saved_copy_verified):
    return confirmed is True and saved_copy_verified is True


def unique_export_name(stem, existing):
    if not stem or "/" in stem or chr(92) in stem or stem in (".", ".."):
        raise ValueError("invalid file stem")
    used = set(existing)
    name = stem + ".mbox"
    index = 2
    while name in used:
        name = f"{stem} {index}.mbox"
        index += 1
    return name


class MailAttachmentPolicy(unittest.TestCase):
    def test_archive_current_mailbox_only(self):
        items = {"a": ("t", "inbox"), "b": ("t", "sent"),
                 "c": ("other", "inbox"), "d": ("t", "inbox")}
        self.assertEqual(archive_scope(items, "t", "inbox"), ("a", "d"))
        self.assertEqual(len(items), 4)

    def test_attachment_removal_requires_both_gates(self):
        for confirmed in (False, True, None):
            for saved in (False, True, None):
                self.assertEqual(may_remove_server_attachment(
                    confirmed=confirmed, saved_copy_verified=saved),
                    confirmed is True and saved is True)

    def test_export_avoids_collision(self):
        self.assertEqual(unique_export_name("Inbox", set()), "Inbox.mbox")
        self.assertEqual(unique_export_name("Inbox",
                         {"Inbox.mbox", "Inbox 2.mbox"}), "Inbox 3.mbox")

    def test_reject_unsafe_stems(self):
        for stem in ("", "..", "a/b", "a" + chr(92) + "b"):
            with self.subTest(stem=stem), self.assertRaises(ValueError):
                unique_export_name(stem, set())


if __name__ == "__main__":
    unittest.main()
