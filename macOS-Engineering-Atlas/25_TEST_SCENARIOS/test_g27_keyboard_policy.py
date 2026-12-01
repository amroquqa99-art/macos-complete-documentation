"""Synthetic candidate shortcut/accessibility policy. No input capture or host mutations."""
import json
import pathlib
import unittest
from dataclasses import dataclass, replace

ROOT=pathlib.Path(__file__).resolve().parents[1]

@dataclass(frozen=True)
class Session:
    generation: int
    granted: frozenset
    active: frozenset=frozenset()

def event(s,generation,action,phase,*,allowed):
    if generation!=s.generation or action not in s.granted:
        return s,False
    if phase=="release":
        return replace(s,active=s.active-{action}),False
    if phase!="press":
        return s,False
    if allowed is not True or action in s.active:
        return s,False
    return replace(s,active=s.active|{action}),True

def change_grants(s,granted):
    granted=frozenset(granted)
    return replace(s,granted=granted,active=s.active & granted)

def eligible(*,context,ime_active,pass_through,target_alive,reserved_conflict):
    if target_alive is not True or reserved_conflict is not False:
        return False
    if context=="full-keyboard-access":
        return pass_through is False and ime_active is False
    if context=="accessibility-pass-through-toggle":
        return True
    if context=="text":
        return ime_active is False
    return context in ("shell","app","finder") and ime_active is False

def recover_focus(preferred,targets):
    return preferred if preferred in targets else next(iter(targets),None)

def conflict(bindings, trigger, scope):
    # Synthetic exact-scope and shell overlap; real keymap normalization is separate.
    return tuple(b for b in bindings if b[0]==trigger and (b[1]==scope or "shell" in (b[1],scope)))

class KeyboardPolicy(unittest.TestCase):
    def test_catalog(self):
        d=json.loads((ROOT/"23_DESIGN_TOKENS/g27-shortcut-contracts.json").read_text())
        entries=d["entries"]
        registry=json.loads((ROOT/"SOURCES.json").read_text())
        ids={s["id"] for s in registry["sources"]}
        self.assertEqual(len(entries),66)
        self.assertEqual(len({x["id"] for x in entries}),len(entries))
        self.assertTrue(all(x["source"] in ids and x["linux_binding"] is None and x["acceptance"]=="OPEN" for x in entries))
    def test_partial_grant_and_stale_generation(self):
        s=Session(2,frozenset({"a"}))
        for gen,key in ((1,"a"),(2,"b")):
            self.assertEqual(event(s,gen,key,"press",allowed=True),(s,False))
    def test_duplicate_activation_and_release(self):
        s=Session(2,frozenset({"a"}))
        s,fire=event(s,2,"a","press",allowed=True)
        self.assertTrue(fire)
        self.assertEqual(event(s,2,"a","press",allowed=True),(s,False))
        s,fire=event(s,2,"a","release",allowed=False)
        self.assertFalse(fire)
        self.assertTrue(event(s,2,"a","press",allowed=True)[1])
    def test_revoke(self):
        s=Session(1,frozenset({"a","b"}),frozenset({"a"}))
        t=change_grants(s,{"b"})
        self.assertEqual(t.active,frozenset())
        self.assertFalse(event(t,1,"a","press",allowed=True)[1])
    def test_context_and_pass_through(self):
        a=dict(context="full-keyboard-access",ime_active=False,pass_through=False,target_alive=True,reserved_conflict=False)
        self.assertTrue(eligible(**a))
        for k,v in (("ime_active",True),("pass_through",True),("target_alive",False),("reserved_conflict",True)):
            self.assertFalse(eligible(**(a|{k:v})))
        self.assertTrue(eligible(**(a|{"context":"accessibility-pass-through-toggle","pass_through":True})))
    def test_focus_recovery(self):
        self.assertEqual(recover_focus("b",("a","b")),"b")
        self.assertEqual(recover_focus("b",("a",)),"a")
        self.assertIsNone(recover_focus("b",()))
    def test_conflict_policy(self):
        b=(("Super+K","shell","reserved"),("Super+C","app","copy"))
        self.assertEqual(conflict(b,"Super+K","app"),(b[0],))
        self.assertEqual(conflict(b,"Super+C","app"),(b[1],))
        self.assertEqual(conflict(b,"Super+F","app"),())

if __name__=="__main__": unittest.main()
