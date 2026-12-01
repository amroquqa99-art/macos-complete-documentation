"""Independent G27-06 candidate semantics; no real Mac or toolkit execution."""
import csv
import json
import pathlib
import unittest
from dataclasses import dataclass, replace

ROOT = pathlib.Path(__file__).resolve().parents[1]

def dispatch(*, enabled, busy, target_alive, explicit, destructive, source):
    if enabled is not True or busy is not False or target_alive is not True:
        return False
    if source not in ("pointer", "keyboard", "accessibility", "default-return"):
        return False
    if destructive is True:
        return explicit is True and source != "default-return"
    return destructive is False

@dataclass(frozen=True)
class Search:
    generation: int
    owner: str
    scope: str
    text: str
    result: tuple = ()

def submit(s, text, scope):
    return replace(s, generation=s.generation+1, text=text, scope=scope, result=())

def receive(s, generation, owner, scope, result):
    if (generation, owner, scope) != (s.generation, s.owner, s.scope):
        return s
    return replace(s, result=tuple(result))

@dataclass(frozen=True)
class Request:
    id: str
    owner: str

def respond(queue, owner, request_id, outcome):
    if outcome not in ("commit", "cancel", "dismiss"):
        raise ValueError("unknown outcome")
    first = next((r for r in queue if r.owner == owner), None)
    if first is None or first.id != request_id:
        return queue, None
    return tuple(r for r in queue if r != first), (first.id, outcome)

def close_owner(queue, owner):
    return tuple(r for r in queue if r.owner != owner), tuple((r.id,"cancel") for r in queue if r.owner == owner)

def draft_result(draft, *, explicit_cancel, explicit_commit):
    if explicit_cancel is True and explicit_commit is True:
        raise ValueError("conflicting action")
    if explicit_cancel is True:
        return "discard", None
    if explicit_commit is True:
        return "commit", draft
    return "preserve", draft

class UnifiedControlPolicy(unittest.TestCase):
    def test_catalog(self):
        d=json.loads((ROOT/"23_DESIGN_TOKENS/g27-control-contracts.json").read_text())
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open() as f:
            ids={r["id"] for r in csv.DictReader(f)}
        self.assertEqual(len(d["controls"]),20)
        self.assertEqual(len({x["id"] for x in d["controls"]}),20)
        for c in d["controls"]:
            self.assertIn(c["atlas_component"],ids)
            self.assertEqual(c["acceptance"],"OPEN")
            self.assertIsNone(c["reference_dimensions"])
            self.assertIsNone(c["reference_motion"])
    def test_dispatch_valid_and_blocked(self):
        args=dict(enabled=True,busy=False,target_alive=True,explicit=True,destructive=False,source="keyboard")
        self.assertTrue(dispatch(**args))
        for key,val in (("enabled",False),("busy",True),("target_alive",False),("source","unknown")):
            self.assertFalse(dispatch(**(args|{key:val})))
    def test_destructive_default_rejected(self):
        a=dict(enabled=True,busy=False,target_alive=True,explicit=True,destructive=True,source="default-return")
        self.assertFalse(dispatch(**a))
        self.assertTrue(dispatch(**(a|{"source":"keyboard"})))
        self.assertFalse(dispatch(**(a|{"source":"pointer","explicit":False})))
    def test_query_generation_and_scope(self):
        s=submit(Search(0,"A","all",""),"text","all")
        t=submit(s,"text","local")
        self.assertEqual(receive(t,s.generation,"A","all",[1]),t)
        self.assertEqual(receive(t,t.generation,"B","local",[2]),t)
        self.assertEqual(receive(t,t.generation,"A","all",[3]),t)
        self.assertEqual(receive(t,t.generation,"A","local",[4]).result,(4,))
    def test_sheet_fifo_and_owner(self):
        q=(Request("1","A"),Request("2","A"),Request("3","B"))
        self.assertEqual(respond(q,"A","2","commit"),(q,None))
        q,r=respond(q,"B","3","cancel")
        self.assertEqual(r,("3","cancel"))
        q,r=respond(q,"A","1","commit")
        self.assertEqual(r,("1","commit"))
        self.assertEqual(respond(q,"A","1","commit"),(q,None))
    def test_owner_destruction_cancels(self):
        q=(Request("1","A"),Request("2","B"),Request("3","A"))
        self.assertEqual(close_owner(q,"A"),((Request("2","B"),),(("1","cancel"),("3","cancel"))))
    def test_dirty_popover(self):
        self.assertEqual(draft_result("edit",explicit_cancel=False,explicit_commit=False),("preserve","edit"))
        self.assertEqual(draft_result("edit",explicit_cancel=True,explicit_commit=False),("discard",None))
        self.assertEqual(draft_result("edit",explicit_cancel=False,explicit_commit=True),("commit","edit"))
        with self.assertRaises(ValueError):
            draft_result("edit",explicit_cancel=True,explicit_commit=True)

if __name__=="__main__":
    unittest.main()
