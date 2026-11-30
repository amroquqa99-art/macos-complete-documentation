"""Independent alert eligibility and capability model, not macOS behavior."""
import unittest
from math import isfinite


def departure_eligible(minutes, *, map_available, location_permission, enabled):
    if type(minutes) not in (int, float) or not isfinite(minutes) or minutes < 0:
        raise ValueError("invalid estimated duration")
    return (minutes <= 180 and map_available is True
            and location_permission is True and enabled is True)


def action_plan(capabilities, requested_actions):
    """Retain an app-owned fallback when notification actions are unavailable."""
    actions = tuple(requested_actions)
    return (actions, ()) if "actions" in capabilities else ((), actions)


def alarm_identity(account, event, occurrence, alert):
    parts = (account, event, occurrence, alert)
    if any(not isinstance(x, str) or not x for x in parts):
        raise ValueError("explicit alarm identity required")
    return parts


class CalendarAlertPolicy(unittest.TestCase):
    def test_travel_boundary(self):
        args = dict(map_available=True, location_permission=True, enabled=True)
        self.assertTrue(departure_eligible(180, **args))
        self.assertFalse(departure_eligible(181, **args))

    def test_permission_and_settings(self):
        args = dict(map_available=True, location_permission=True, enabled=True)
        for key in args:
            with self.subTest(key=key):
                self.assertFalse(departure_eligible(30, **(args | {key: False})))

    def test_invalid_estimates(self):
        for value in (-1, float("nan"), float("inf"), True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                departure_eligible(value, map_available=True,
                                   location_permission=True, enabled=True)

    def test_actions_supported_and_fallback(self):
        requested = ("snooze", "open")
        self.assertEqual(action_plan({"actions"}, requested), (requested, ()))
        self.assertEqual(action_plan(set(), requested), ((), requested))

    def test_identity_distinguishes_occurrences(self):
        first = alarm_identity("a", "e", "first", "alert")
        second = alarm_identity("a", "e", "second", "alert")
        self.assertNotEqual(first, second)
        self.assertEqual(first, alarm_identity("a", "e", "first", "alert"))
        with self.assertRaises(ValueError):
            alarm_identity("a", "", "first", "alert")


if __name__ == "__main__":
    unittest.main()
