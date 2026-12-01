"""Synthetic G27-09 policies; no real desktop or D-Bus writes."""
import csv
import json
import pathlib
import unittest
from dataclasses import dataclass, replace

ROOT=pathlib.Path(__file__).resolve().parents[1]

@dataclass(frozen=True)
class State:
    confirmed: object
    generation: int=0
    requested: object=None
    status: str="confirmed"

def request(s,value,*,available,writable,authorized):
    if available is not True or writable is not True or authorized is not True:
        return replace(s, generation=s.generation+1, requested=None,status="blocked")
    return replace(s,generation=s.generation+1,requested=value,status="pending")

def readback(s,generation,value,*,read_ok):
    if generation!=s.generation or s.status!="pending":
        return s
    if read_ok is not True:
        return replace(s,status="uncertain")
    return replace(s,confirmed=value,status="confirmed" if value==s.requested else "mismatch")

def rollback_allowed(*,owned,observed_write,current,revision_expected,revision_current):
    return (owned is True and current==observed_write and
            (revision_expected is None or revision_expected==revision_current))

def conditional_colors(style):
    if style=="tinted": return ("combined-icon-widget-folder-color",)
    if style in ("default","dark","clear"): return ("folder-color",)
    raise ValueError("unknown icon style")

def track_click(mode,modifier):
    if mode not in ("page","jump") or type(modifier) is not bool:
        raise ValueError("invalid track action")
    return {"page":"jump","jump":"page"}[mode] if modifier else mode

def checkpoint_success(expected_devices,results):
    expected=set(expected_devices)
    return bool(expected) and expected==set(results) and all(type(v) is int and v==0 for v in results.values())

class SettingsPolicy(unittest.TestCase):
    def test_catalog(self):
        data=json.loads((ROOT/"23_DESIGN_TOKENS/g27-settings-catalog.json").read_text())
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open() as f:
            ids={r["id"] for r in csv.DictReader(f)}
        s=data["settings"]
        self.assertEqual(len(s),72)
        self.assertEqual(len({x["id"] for x in s}),len(s))
        for x in s:
            self.assertIn(x["atlas_component"],ids)
            self.assertEqual(x["acceptance"],"OPEN")
            self.assertIsNone(x["backend_binding"])
            self.assertIsNone(x["reference_default"])
    def test_no_optimistic_success(self):
        s=request(State(False),True,available=True,writable=True,authorized=True)
        self.assertEqual((s.confirmed,s.status),(False,"pending"))
        self.assertEqual(readback(s,1,True,read_ok=True).status,"confirmed")
        self.assertEqual(readback(s,1,False,read_ok=True).status,"mismatch")
        self.assertEqual(readback(s,1,None,read_ok=False).status,"uncertain")
    def test_denial_and_stale_response(self):
        s=request(State(False),True,available=True,writable=True,authorized=True)
        t=request(s,False,available=True,writable=False,authorized=True)
        self.assertEqual(t.status,"blocked")
        self.assertEqual(readback(t,1,True,read_ok=True),t)
    def test_rollback_ownership_and_revision(self):
        a=dict(owned=True,observed_write=2,current=2,revision_expected="b",revision_current="b")
        self.assertTrue(rollback_allowed(**a))
        for k,v in (("owned",False),("current",3),("revision_current","c")):
            self.assertFalse(rollback_allowed(**(a|{k:v})))
    def test_conditional_colors(self):
        self.assertEqual(conditional_colors("tinted"),("combined-icon-widget-folder-color",))
        for v in ("default","dark","clear"):
            self.assertEqual(conditional_colors(v),("folder-color",))
    def test_track_modifier_does_not_mutate_preference(self):
        self.assertEqual(track_click("page",True),"jump")
        self.assertEqual(track_click("page",False),"page")
        self.assertEqual(track_click("jump",True),"page")
    def test_checkpoint_partial_failure(self):
        self.assertTrue(checkpoint_success(["a","b"],{"a":0,"b":0}))
        for results in ({"a":0},{"a":0,"b":1},{"a":False,"b":0},{"a":0,"b":0,"c":0}):
            self.assertFalse(checkpoint_success(["a","b"],results))
        self.assertFalse(checkpoint_success([],{}))

if __name__=="__main__": unittest.main()
