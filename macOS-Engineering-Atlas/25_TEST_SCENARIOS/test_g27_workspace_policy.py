"""Synthetic candidate state contracts, not macOS runtime evidence."""
from dataclasses import dataclass, replace
import math
import unittest

@dataclass(frozen=True)
class Swipe:
    generation: int
    fingers: int
    target: str
    delta: float = 0
    active: bool = True

def update(g, generation, fingers, delta):
    if not g.active or generation != g.generation:
        return g
    if fingers != g.fingers:
        return replace(g, active=False)
    if type(delta) not in (float, int) or not math.isfinite(delta):
        raise ValueError("finite displacement required")
    return replace(g, delta=g.delta+delta)

def finish(g, generation, *, cancelled, targets, threshold):
    if type(threshold) not in (float,int) or not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("positive threshold required")
    if generation != g.generation or not g.active:
        return g, None
    closed = replace(g, active=False)
    if cancelled is not False or g.target not in targets or g.delta < threshold:
        return closed, None
    return closed, g.target

def clear_group(records, app):
    return tuple(r for r in records if r[1] != app)

def rehome(membership, removed, survivor, spaces):
    if removed == survivor or removed not in spaces or survivor not in spaces:
        raise ValueError("invalid rehome")
    if any(v not in spaces for v in membership.values()):
        raise ValueError("invalid window membership")
    return {w: survivor if s == removed else s for w,s in membership.items()}

class WorkspacePolicy(unittest.TestCase):
    def test_reverse_before_release(self):
        g = Swipe(1,4,"B")
        g = update(g,1,4,80)
        g = update(g,1,4,-50)
        self.assertEqual(g.delta,30)
        self.assertIsNone(finish(g,1,cancelled=False,targets={"B"},threshold=50)[1])

    def test_commit_once(self):
        g = update(Swipe(1,4,"B"),1,4,60)
        g, target = finish(g,1,cancelled=False,targets={"B"},threshold=50)
        self.assertEqual(target,"B")
        self.assertIsNone(finish(g,1,cancelled=False,targets={"B"},threshold=50)[1])

    def test_stale_updates_and_finish(self):
        g = Swipe(2,4,"C")
        self.assertEqual(update(g,1,4,100),g)
        self.assertEqual(finish(g,1,cancelled=False,targets={"C"},threshold=50),(g,None))

    def test_finger_change_cancels(self):
        g = update(Swipe(1,4,"B"),1,4,80)
        g = update(g,1,3,10)
        self.assertFalse(g.active)
        self.assertIsNone(finish(g,1,cancelled=False,targets={"B"},threshold=50)[1])

    def test_target_removal_and_cancellation(self):
        g = update(Swipe(1,4,"B"),1,4,80)
        for cancelled,targets in ((True,{"B"}),(False,{"A"}),(None,{"B"})):
            self.assertIsNone(finish(g,1,cancelled=cancelled,targets=targets,threshold=50)[1])

    def test_clear_preserves_other_app(self):
        self.assertEqual(clear_group(((1,"a"),(2,"b"),(3,"a")),"a"),((2,"b"),))

    def test_rehome_preserves_windows(self):
        before = {"w1":"A","w2":"B","w3":"C"}
        after = rehome(before,"B","A",{"A","B","C"})
        self.assertEqual(after,{"w1":"A","w2":"A","w3":"C"})
        self.assertEqual(set(before),set(after))
        with self.assertRaises(ValueError):
            rehome(before,"B","D",{"A","B","C"})

    def test_invalid_numeric(self):
        with self.assertRaises(ValueError):
            update(Swipe(1,4,"B"),1,4,float("nan"))
        with self.assertRaises(ValueError):
            finish(Swipe(1,4,"B"),1,cancelled=False,targets={"B"},threshold=0)

if __name__ == "__main__":
    unittest.main()
