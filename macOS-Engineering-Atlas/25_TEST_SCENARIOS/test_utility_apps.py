"""Candidate utility-app policies, not Apple runtime verification."""
from dataclasses import dataclass, replace
from decimal import Decimal, ROUND_HALF_UP
import unittest


def display_round(value, places):
    if not isinstance(value, Decimal) or type(places) is not int or places < 0:
        raise ValueError("explicit decimal value and nonnegative places required")
    # Candidate tie policy only; Apple tie behavior is not established.
    return value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def repeat_multiply(value, operand):
    return value * operand


def programmer_division(left, right):
    if type(left) is not int or type(right) is not int:
        raise ValueError("integers required")
    if right == 0:
        raise ZeroDivisionError
    # Candidate arbitrary-width truncation toward zero; not Apple's width policy.
    result = abs(left) // abs(right)
    return -result if (left < 0) != (right < 0) else result


def rpn_exchange(stack):
    if len(stack) < 2:
        raise ValueError("underflow")
    return (*stack[:-2], stack[-1], stack[-2])


@dataclass(frozen=True)
class Timer:
    duration: int
    started_at: int
    paused_remaining: int | None = None

    def __post_init__(self):
        if type(self.duration) is not int or self.duration <= 0:
            raise ValueError("positive integer duration required")
        if self.paused_remaining is not None and not 0 <= self.paused_remaining <= self.duration:
            raise ValueError("invalid paused remainder")

    def remaining(self, elapsed):
        if elapsed < self.started_at:
            raise ValueError("nonmonotonic test clock")
        if self.paused_remaining is not None:
            return self.paused_remaining
        return max(0, self.duration - (elapsed - self.started_at))

    def pause(self, elapsed):
        remaining = self.remaining(elapsed)
        if remaining == 0 or self.paused_remaining is not None:
            return self
        return replace(self, paused_remaining=remaining)

    def resume(self, elapsed):
        self.remaining(elapsed)
        if self.paused_remaining is None or self.paused_remaining == 0:
            return self
        return Timer(self.paused_remaining, elapsed)


def weather_menu_location(saved):
    return saved[0] if saved else None


def may_fetch_precise_location(*, global_permission, app_permission):
    return global_permission is True and app_permission is True


def alert_allowed(*, os_enabled, location_enabled, provider_available):
    return all(x is True for x in (os_enabled, location_enabled, provider_available))


class UtilityPolicy(unittest.TestCase):
    def test_display_does_not_replace_stored_value(self):
        original = Decimal("9.9")
        self.assertEqual(display_round(original, 0), Decimal("10"))
        self.assertEqual(original, Decimal("9.9"))

    def test_repeat(self):
        current = Decimal("2")
        for expected in (4, 8, 16):
            current = repeat_multiply(current, Decimal("2"))
            self.assertEqual(current, expected)

    def test_programmer_candidate_truncation(self):
        self.assertEqual(programmer_division(99, 10), 9)
        self.assertEqual(programmer_division(-99, 10), -9)
        with self.assertRaises(ZeroDivisionError):
            programmer_division(99, 0)

    def test_rpn_underflow(self):
        self.assertEqual(rpn_exchange((1, 2, 3)), (1, 3, 2))
        with self.assertRaises(ValueError):
            rpn_exchange((1,))

    def test_independent_timers(self):
        a, b = Timer(60, 100), Timer(120, 100)
        paused = a.pause(110)
        self.assertEqual(paused.remaining(140), 50)
        self.assertEqual(b.remaining(140), 80)
        self.assertEqual(paused.resume(140).remaining(150), 40)
        self.assertEqual(b.remaining(240), 0)

    def test_timer_invalid_duration(self):
        for duration in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                Timer(duration, 100)

    def test_timer_repeated_transitions(self):
        timer = Timer(60, 100)
        paused = timer.pause(110)
        self.assertEqual(paused.pause(120), paused)
        self.assertEqual(paused.resume(130).resume(140).remaining(150), 30)
        self.assertEqual(timer.pause(160), timer)
        self.assertEqual(timer.resume(170).remaining(170), 0)
        with self.assertRaises(ValueError):
            paused.resume(99)

    def test_menu_order_and_permission(self):
        self.assertEqual(weather_menu_location(("a", "b")), "a")
        self.assertEqual(weather_menu_location(("b", "a")), "b")
        self.assertIsNone(weather_menu_location(()))
        self.assertFalse(may_fetch_precise_location(global_permission=True, app_permission=False))
        self.assertFalse(may_fetch_precise_location(global_permission=False, app_permission=True))
        self.assertTrue(may_fetch_precise_location(global_permission=True, app_permission=True))

    def test_alert_gates(self):
        args = dict(os_enabled=True, location_enabled=True, provider_available=True)
        self.assertTrue(alert_allowed(**args))
        for key in args:
            self.assertFalse(alert_allowed(**(args | {key: False})))
            self.assertFalse(alert_allowed(**(args | {key: None})))


if __name__ == "__main__":
    unittest.main()
