import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "atlas_motion_transition", ROOT / "26_INTERACTIVE_EXAMPLES/motion_transition.py"
)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


class MotionTransitionContracts(unittest.TestCase):
    def test_model_and_display_differ(self):
        t = model.Transition()
        t.retarget(10, 2, 0)
        self.assertEqual(t.target, 10)
        self.assertEqual(t.advance(1), 5)
        self.assertEqual(t.advance(2), 10)
        self.assertEqual(t.events, [(1, "completed")])

    def test_reverse_preserves_position(self):
        t = model.Transition()
        t.retarget(10, 2, 0)
        t.retarget(0, 1, 1)
        self.assertEqual(t.value, 5)
        self.assertEqual(t.advance(1.5), 2.5)
        self.assertEqual(t.advance(2), 0)
        self.assertEqual(t.events, [(1, "superseded"), (2, "completed")])

    def test_cancel_freezes_current_value(self):
        t = model.Transition()
        t.retarget(10, 2, 0)
        t.cancel(1)
        self.assertEqual(t.target, 5)
        self.assertEqual(t.advance(100), 5)
        self.assertEqual(t.events, [(1, "cancelled")])

    def test_stale_and_early_callbacks(self):
        t = model.Transition()
        old = t.retarget(10, 2, 0)
        new = t.retarget(20, 2, 1)
        self.assertFalse(t.accept_completion(old, 2))
        self.assertFalse(t.accept_completion(new, 2))
        self.assertTrue(t.accept_completion(new, 3))
        self.assertFalse(t.accept_completion(new, 4))
        self.assertEqual(t.events, [(old, "superseded"), (new, "completed")])

    def test_reduced_midflight_then_disable(self):
        t = model.Transition()
        t.retarget(10, 2, 0)
        t.set_reduced(True, 1)
        self.assertEqual(t.value, 10)
        t.retarget(20, 2, 1)
        self.assertEqual(t.value, 20)
        t.set_reduced(False, 2)
        t.retarget(0, 2, 2)
        self.assertEqual(t.advance(3), 10)

    def test_zero_duration_and_noop(self):
        t = model.Transition()
        t.retarget(3, 0, 0)
        t.retarget(3, 5, 0)
        self.assertEqual(t.events, [(1, "completed"), (2, "completed")])
        self.assertFalse(t.active)

    def test_invalid_and_backward_time(self):
        t = model.Transition()
        for value in (float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                t.retarget(value, 1, 0)
        with self.assertRaises(ValueError):
            t.retarget(2, -1, 0)
        t.advance(1)
        with self.assertRaises(ValueError):
            t.advance(0)
        self.assertEqual(t.generation, 0)

    def test_retarget_after_old_completion(self):
        t = model.Transition()
        t.retarget(2, 1, 0)
        t.retarget(4, 1, 2)
        self.assertEqual(t.events, [(1, "completed")])
        self.assertEqual(t.origin, 2)
