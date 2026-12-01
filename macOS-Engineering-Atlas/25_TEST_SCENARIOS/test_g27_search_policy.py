"""G27-11 synthetic policy checks; no live clipboard, app launch or provider calls."""
import csv
import json
import pathlib
import unittest
from dataclasses import dataclass, replace
ROOT=pathlib.Path(__file__).resolve().parents[1]

@dataclass(frozen=True)
class Query:
    generation:int
    allowed:frozenset
    epoch:int
    results:tuple=()

def receive(q,generation,provider,epoch,items):
    if generation!=q.generation or provider not in q.allowed or epoch!=q.epoch:
        return q
    return replace(q,results=tuple(items))

def can_invoke(*,registered,explicit,authorized,arguments_valid,target_current,consequential,confirmation_matches):
    return (registered is True and explicit is True and authorized is True and
            arguments_valid is True and target_current is True and
            (consequential is False or (consequential is True and confirmation_matches is True)))

def add_alias(aliases,key,action,registered):
    if not isinstance(key,str) or not key.strip() or action not in registered:
        raise ValueError("invalid alias")
    key=key.strip().casefold()
    if key in aliases and aliases[key]!=action:
        raise ValueError("alias collision")
    return aliases|{key:action}

def capture_allowed(*,opted_in,capability,unlocked,source_allowed,generation,current_generation,bytes_read,budget):
    return (opted_in is True and capability is True and unlocked is True and
            source_allowed is True and generation==current_generation and
            type(bytes_read) is int and type(budget) is int and 0<=bytes_read<=budget)

def launch_status(accepted,ready):
    if accepted is not True: return "failed"
    if ready is True: return "ready"
    return "accepted-not-confirmed-ready"

class SearchPolicy(unittest.TestCase):
    def test_catalog(self):
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open() as f:
            ids={r["id"] for r in csv.DictReader(f)}
        entries=json.loads((ROOT/"23_DESIGN_TOKENS/g27-search-capabilities.json").read_text())["capabilities"]
        self.assertEqual(len(entries),25)
        self.assertEqual(len({x["id"] for x in entries}),25)
        self.assertTrue(all(x["atlas_component"] in ids and x["binding"] is None and x["acceptance"]=="OPEN" for x in entries))
    def test_stale_or_excluded(self):
        q=Query(3,frozenset({"files"}),2)
        for gen,p,ep in ((2,"files",2),(3,"private",2),(3,"files",1)):
            self.assertEqual(receive(q,gen,p,ep,["x"]),q)
        self.assertEqual(receive(q,3,"files",2,["x"]).results,("x",))
    def test_action_gate(self):
        a=dict(registered=True,explicit=True,authorized=True,arguments_valid=True,target_current=True,consequential=True,confirmation_matches=True)
        self.assertTrue(can_invoke(**a))
        for k in ("registered","explicit","authorized","arguments_valid","target_current","confirmation_matches"):
            self.assertFalse(can_invoke(**(a|{k:False})))
        self.assertTrue(can_invoke(**(a|{"consequential":False,"confirmation_matches":False})))
    def test_alias_collision(self):
        a=add_alias({},"FT","call",{"call","email"})
        self.assertEqual(a,{"ft":"call"})
        with self.assertRaises(ValueError): add_alias(a,"ft","email",{"call","email"})
        with self.assertRaises(ValueError): add_alias(a,"other","unknown",{"call"})
    def test_capture_gate(self):
        a=dict(opted_in=True,capability=True,unlocked=True,source_allowed=True,generation=1,current_generation=1,bytes_read=10,budget=20)
        self.assertTrue(capture_allowed(**a))
        for k,v in (("opted_in",False),("capability",False),("unlocked",False),("source_allowed",None),("current_generation",2),("bytes_read",21),("bytes_read",-1)):
            self.assertFalse(capture_allowed(**(a|{k:v})))
    def test_launch_not_ready(self):
        self.assertEqual(launch_status(True,None),"accepted-not-confirmed-ready")
        self.assertEqual(launch_status(True,True),"ready")
        self.assertEqual(launch_status(False,True),"failed")

if __name__=="__main__": unittest.main()
