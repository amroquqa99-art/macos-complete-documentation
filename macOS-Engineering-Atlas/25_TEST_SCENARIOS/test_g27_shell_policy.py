"""Synthetic independent shell policies, not macOS measurements."""
import unittest

def background_notice(app_id, confirmed, notified):
    if not isinstance(app_id, str) or not app_id or confirmed is not True:
        return False, frozenset(notified)
    seen = frozenset(notified)
    return app_id not in seen, seen | {app_id}

def overflow_projection(items, capacity):
    # Capacity is synthetic item count, not measured Apple geometry.
    items = tuple(items)
    if type(capacity) is not int or capacity < 0 or len(set(items)) != len(items):
        raise ValueError("invalid projection")
    if len(items) <= capacity:
        return items, ()
    # reserve a slot for overflow; zero capacity requires external fallback.
    visible_count = max(0, capacity - 1)
    return items[:visible_count], items[visible_count:]

def title_action(preference):
    if preference not in ("fill", "zoom", "minimize", "none"):
        raise ValueError("unknown title preference")
    return () if preference == "none" else (preference,)

def edit_layout(layout, new_order, service_state):
    if len(set(layout)) != len(layout) or len(set(new_order)) != len(new_order):
        raise ValueError("duplicate control identity")
    if set(layout) != set(new_order):
        raise ValueError("reorder cannot add or remove controls")
    return tuple(new_order), dict(service_state)

class ShellPolicy(unittest.TestCase):
    def test_background_notice_once(self):
        first, seen = background_notice("app.a", True, ())
        self.assertTrue(first)
        self.assertFalse(background_notice("app.a", True, seen)[0])
        self.assertTrue(background_notice("app.b", True, seen)[0])

    def test_unknown_background_not_reported(self):
        for value in (None, False, 1):
            self.assertEqual(background_notice("app.a", value, ()), (False, frozenset()))

    def test_overflow_preserves_ids_and_order(self):
        items = ("wifi", "audio", "clock")
        for capacity in (0, 1, 2, 3, 4):
            visible, hidden = overflow_projection(items, capacity)
            self.assertEqual(visible + hidden, items)
            self.assertLessEqual(len(visible), capacity)
            if hidden and capacity:
                self.assertLessEqual(len(visible) + 1, capacity)

    def test_overflow_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            overflow_projection(("a", "a"), 2)

    def test_title_dispatch(self):
        for action in ("fill", "zoom", "minimize"):
            self.assertEqual(title_action(action), (action,))
        self.assertEqual(title_action("none"), ())
        with self.assertRaises(ValueError):
            title_action("fullscreen")

    def test_layout_edit_does_not_mutate_service(self):
        state = {"wifi": False, "audio": 30}
        order, result = edit_layout(("wifi", "audio"), ("audio", "wifi"), state)
        self.assertEqual(order, ("audio", "wifi"))
        self.assertEqual(result, state)
        with self.assertRaises(ValueError):
            edit_layout(("wifi", "audio"), ("audio",), state)

if __name__ == "__main__":
    unittest.main()
