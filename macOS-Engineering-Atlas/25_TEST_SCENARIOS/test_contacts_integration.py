"""Independent candidate policy; not Apple runtime."""
import unittest


def directory_state(*, connected, query, results):
    if connected is not True:
        return ("offline", ())
    if not isinstance(query, str) or not query.strip():
        return ("idle", ())
    return ("results", tuple(results))


def permitted_fields(*, authorized, requested, available):
    if authorized is not True:
        return frozenset()
    return frozenset(requested) & frozenset(available)


def birthday_projection(source_id, calendar_system, date_fields):
    if not isinstance(source_id, str) or not source_id:
        raise ValueError("explicit source identity required")
    if calendar_system not in {"gregorian", "chinese", "hebrew", "islamic"}:
        raise ValueError("calendar system unsupported")
    return (source_id, calendar_system, tuple(date_fields), "read_only")


def directory_copy_allowed(*, confirmed, writable):
    return confirmed is True and writable is True


class ContactsIntegrationPolicy(unittest.TestCase):
    def test_offline_distinct_from_empty(self):
        self.assertEqual(directory_state(connected=False, query="x", results=["stale"]),
                         ("offline", ()))
        self.assertEqual(directory_state(connected=True, query="x", results=[]),
                         ("results", ()))

    def test_directory_query_required(self):
        self.assertEqual(directory_state(connected=True, query=" ", results=["x"]),
                         ("idle", ()))

    def test_minimal_fields_and_revocation(self):
        args = dict(requested={"FN"}, available={"FN", "NOTE"})
        self.assertEqual(permitted_fields(authorized=True, **args), {"FN"})
        self.assertEqual(permitted_fields(authorized=False, **args), set())
        self.assertEqual(permitted_fields(authorized=None, **args), set())

    def test_birthday_keeps_calendar_identity(self):
        a = birthday_projection("a", "hebrew", (1, 2))
        b = birthday_projection("a", "gregorian", (1, 2))
        self.assertNotEqual(a, b)
        self.assertEqual(a[-1], "read_only")
        with self.assertRaises(ValueError):
            birthday_projection("a", "unknown", (1, 2))

    def test_directory_copy_explicit(self):
        self.assertTrue(directory_copy_allowed(confirmed=True, writable=True))
        self.assertFalse(directory_copy_allowed(confirmed=False, writable=True))
        self.assertFalse(directory_copy_allowed(confirmed=True, writable=False))
        self.assertFalse(directory_copy_allowed(confirmed=None, writable=True))


if __name__ == "__main__":
    unittest.main()
