"""Independent candidate policies; not measurements of Apple applications."""
from dataclasses import dataclass
from datetime import date
import unittest


LOCKED_ACTIONS = frozenset({
    "move", "copy", "cut", "resize", "rotate", "align", "group",
    "reorder", "copy_style",
})
KNOWN_ACTIONS = LOCKED_ACTIONS | {"edit", "delete", "unlock", "lock"}


def may_edit(action, *, role, locked, submitted_epoch, current_epoch):
    if action not in KNOWN_ACTIONS or role not in ("owner", "editor"):
        return False
    if submitted_epoch != current_epoch:
        return False
    if locked and action != "unlock":
        return False
    return True


@dataclass(frozen=True)
class Entry:
    entry_id: str
    journal_id: str
    entry_date: date


def export_selection(entries, *, journal_id, start, end, authorized):
    """Candidate: explicit single-journal scope and inclusive civil dates."""
    if authorized is not True:
        raise PermissionError("export authorization required")
    if not journal_id or type(start) is not date or type(end) is not date or start > end:
        raise ValueError("explicit journal and valid range required")
    seen = set()
    result = []
    for entry in entries:
        if entry.journal_id == journal_id and start <= entry.entry_date <= end:
            if entry.entry_id in seen:
                raise ValueError("duplicate selected entry ID")
            seen.add(entry.entry_id)
            result.append(entry)
    return tuple(sorted(result, key=lambda e: (e.entry_date, e.entry_id)))


class FreeformJournalPolicy(unittest.TestCase):
    def test_lock_guards(self):
        for action in LOCKED_ACTIONS | {"edit", "delete"}:
            with self.subTest(action=action):
                self.assertFalse(may_edit(action, role="editor", locked=True,
                                          submitted_epoch=1, current_epoch=1))
                self.assertTrue(may_edit(action, role="editor", locked=False,
                                         submitted_epoch=1, current_epoch=1))

    def test_view_only_cannot_unlock(self):
        self.assertFalse(may_edit("unlock", role="viewer", locked=True,
                                  submitted_epoch=1, current_epoch=1))
        self.assertTrue(may_edit("unlock", role="editor", locked=True,
                                 submitted_epoch=1, current_epoch=1))

    def test_revoked_and_unknown_mutations(self):
        for action in ("move", "unlock"):
            self.assertFalse(may_edit(action, role="editor", locked=False,
                                      submitted_epoch=1, current_epoch=2))
        self.assertFalse(may_edit("unrecognized", role="owner", locked=False,
                                  submitted_epoch=2, current_epoch=2))

    def test_export_scope_boundaries_order(self):
        d1, d2 = date(2026, 11, 30), date(2026, 12, 1)
        entries = (Entry("c", "A", d2), Entry("secret", "B", d1),
                   Entry("a", "A", d1), Entry("old", "A", date(2026, 11, 29)))
        selected = export_selection(entries, journal_id="A", start=d1, end=d2,
                                    authorized=True)
        self.assertEqual(tuple(e.entry_id for e in selected), ("a", "c"))

    def test_export_denial_and_bad_range(self):
        d1, d2 = date(2026, 11, 30), date(2026, 12, 1)
        for allowed in (False, None, 1):
            with self.assertRaises(PermissionError):
                export_selection((), journal_id="A", start=d1, end=d2,
                                 authorized=allowed)
        with self.assertRaises(ValueError):
            export_selection((), journal_id="A", start=d2, end=d1, authorized=True)

    def test_duplicate_export_ids_fail_closed(self):
        day = date(2026, 12, 1)
        entry = Entry("a", "A", day)
        with self.assertRaises(ValueError):
            export_selection((entry, entry), journal_id="A", start=day, end=day,
                             authorized=True)


if __name__ == "__main__":
    unittest.main()
