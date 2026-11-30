"""Candidate date and recurrence-identity policies, not an iCalendar engine."""
from datetime import date, datetime, timedelta, timezone
import unittest


def all_day_dates(start, end=None):
    if type(start) is not date or (end is not None and type(end) is not date):
        raise ValueError("date-only values required")
    end = end if end is not None else start + timedelta(days=1)
    if end <= start:
        raise ValueError("exclusive end must follow start")
    return tuple(start + timedelta(days=i) for i in range((end - start).days))


def display_time(value, kind, zone):
    if kind == "floating" and value.tzinfo is None:
        return value
    if kind == "zoned" and value.utcoffset() is not None:
        return value.astimezone(zone)
    raise ValueError("inconsistent event time representation")


def move_occurrence(uid, original, new_start):
    if not uid or type(original) is not type(new_start):
        raise ValueError("invalid occurrence")
    return {"identity": (uid, original), "start": new_start}


class CalendarTimePolicy(unittest.TestCase):
    def test_single_day_default(self):
        self.assertEqual(all_day_dates(date(2028, 2, 29)), (date(2028, 2, 29),))

    def test_exclusive_end(self):
        self.assertEqual(all_day_dates(date(2028, 2, 28), date(2028, 3, 1)),
                         (date(2028, 2, 28), date(2028, 2, 29)))

    def test_invalid_date_range(self):
        with self.assertRaises(ValueError):
            all_day_dates(date(2030, 1, 1), date(2030, 1, 1))
        with self.assertRaises(ValueError):
            all_day_dates(datetime(2030, 1, 1))

    def test_floating_unchanged(self):
        t = datetime(2030, 1, 1, 9)
        self.assertEqual(display_time(t, "floating", timezone(timedelta(hours=3))), t)

    def test_zoned_preserves_instant(self):
        t = datetime(2030, 1, 1, 9, tzinfo=timezone.utc)
        moved = display_time(t, "zoned", timezone(timedelta(hours=3)))
        self.assertEqual(moved.hour, 12)
        self.assertEqual(moved, t)

    def test_invalid_representation(self):
        with self.assertRaises(ValueError):
            display_time(datetime(2030, 1, 1, 9), "zoned", timezone.utc)

    def test_override_preserves_identity(self):
        original, moved = date(2030, 1, 4), date(2030, 1, 3)
        result = move_occurrence("synthetic-series", original, moved)
        self.assertEqual(result["identity"], ("synthetic-series", original))
        self.assertEqual(result["start"], moved)


if __name__ == "__main__":
    unittest.main()
