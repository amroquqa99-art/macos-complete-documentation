"""Independent Safari-inspired data policy; no browser or Apple runtime claims."""
from dataclasses import dataclass, replace
from datetime import datetime, timezone
import unittest


@dataclass(frozen=True)
class ReadingEntry:
    entry_id: str
    read: bool = False
    offline_ready: bool = False

    def mark_read(self, value):
        if type(value) is not bool:
            raise ValueError("explicit read status required")
        return replace(self, read=value)

    def finish_snapshot(self, *, verified):
        if verified is not True:
            return self
        return replace(self, offline_ready=True)


def clear_history(records, *, since):
    """Candidate inclusive cutoff. Apple cutoff boundary remains unmeasured."""
    if not isinstance(since, datetime) or since.utcoffset() is None:
        raise ValueError("timezone-aware cutoff required")
    for stamp in records.values():
        if not isinstance(stamp, datetime) or stamp.utcoffset() is None:
            raise ValueError("timezone-aware record required")
    return {key: stamp for key, stamp in records.items() if stamp < since}


def reader_remote_allowed(*, offline, explicit_permission):
    return offline is False and explicit_permission is True


def autofill_allowed(category, enabled_categories, *, authorized):
    categories = {"contacts", "credentials", "cards", "other"}
    if category not in categories or category not in enabled_categories:
        return False
    # Candidate explicit authentication policy for sensitive data.
    return category not in {"credentials", "cards"} or authorized is True


class SafariReadingPolicy(unittest.TestCase):
    def test_read_state_independent_of_snapshot(self):
        entry = ReadingEntry("article")
        self.assertTrue(entry.mark_read(True).read)
        self.assertFalse(entry.mark_read(True).offline_ready)
        self.assertFalse(entry.finish_snapshot(verified=True).read)

    def test_snapshot_only_after_verification(self):
        entry = ReadingEntry("article")
        self.assertFalse(entry.finish_snapshot(verified=False).offline_ready)
        self.assertFalse(entry.finish_snapshot(verified=None).offline_ready)
        self.assertTrue(entry.finish_snapshot(verified=True).offline_ready)

    def test_history_cutoff_and_nonmutation(self):
        earlier = datetime(2030, 1, 1, tzinfo=timezone.utc)
        cutoff = datetime(2030, 1, 2, tzinfo=timezone.utc)
        records = {"old": earlier, "new": cutoff}
        self.assertEqual(clear_history(records, since=cutoff), {"old": earlier})
        self.assertEqual(len(records), 2)
        with self.assertRaises(ValueError):
            clear_history(records, since=datetime(2030, 1, 2))

    def test_offline_never_requests_remote(self):
        self.assertFalse(reader_remote_allowed(offline=True, explicit_permission=True))
        self.assertFalse(reader_remote_allowed(offline=False, explicit_permission=False))
        self.assertTrue(reader_remote_allowed(offline=False, explicit_permission=True))
        self.assertFalse(reader_remote_allowed(offline=None, explicit_permission=True))

    def test_sensitive_autofill_gates(self):
        enabled = {"credentials", "cards", "contacts"}
        self.assertFalse(autofill_allowed("credentials", enabled, authorized=False))
        self.assertTrue(autofill_allowed("credentials", enabled, authorized=True))
        self.assertFalse(autofill_allowed("cards", enabled, authorized=None))
        self.assertTrue(autofill_allowed("contacts", enabled, authorized=False))
        self.assertFalse(autofill_allowed("other", enabled, authorized=True))
        self.assertFalse(autofill_allowed("unknown", enabled, authorized=True))


if __name__ == "__main__":
    unittest.main()
