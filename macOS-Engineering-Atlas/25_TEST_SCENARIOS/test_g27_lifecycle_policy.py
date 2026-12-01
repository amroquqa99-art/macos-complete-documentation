"""Synthetic lifecycle policy; never performs auth, power or hardware operations."""
import csv
import json
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]

def unlock(*,authenticated,session_matches,generation_matches):
    return authenticated is True and session_matches is True and generation_matches is True

def dispatch(*,authorized,confirmed,inhibited,already_sent,action):
    return (action in {"logout","restart","poweroff","sleep"} and
            authorized is True and confirmed is True and inhibited is False and already_sent is False)

def readiness(accepted,observed):
    if accepted is not True:
        return "denied"
    return "observed" if observed is True else "pending"

def display_access(*,locked,auth_required,authenticated):
    return locked is False and (auth_required is False or
            (auth_required is True and authenticated is True))

def profile_state(requested,confirmed):
    return {"requested":requested,"effective":confirmed}

def single_owner(owners):
    return len(owners)==1 and bool(owners[0])

class LifecyclePolicy(unittest.TestCase):
    def test_catalog(self):
        d=json.loads((ROOT/"23_DESIGN_TOKENS/g27-lifecycle-capabilities.json").read_text())
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open() as f:
            ids={r["id"] for r in csv.DictReader(f)}
        caps=d["capabilities"]
        names={x["id"] for x in caps}
        self.assertEqual(len(caps),30)
        self.assertEqual(len(names),30)
        self.assertTrue(all(x["atlas_component"] in ids and x["binding"] is None and x["reference_measurement"] is None and x["acceptance"]=="OPEN" for x in caps))
        fixtures=d["fixtures"]
        self.assertEqual(len(fixtures),41)
        self.assertEqual(len({x["id"] for x in fixtures}),41)
        self.assertTrue(all(x["capability"] in names and x["executed"] is False for x in fixtures))
    def test_authentication(self):
        a=dict(authenticated=True,session_matches=True,generation_matches=True)
        self.assertTrue(unlock(**a))
        for k in a:
            for v in (False,None):
                self.assertFalse(unlock(**(a|{k:v})))
    def test_dispatch(self):
        a=dict(authorized=True,confirmed=True,inhibited=False,already_sent=False,action="sleep")
        self.assertTrue(dispatch(**a))
        for k,v in (("authorized",False),("confirmed",False),("inhibited",True),("inhibited",None),("already_sent",True),("action","shell")):
            self.assertFalse(dispatch(**(a|{k:v})))
    def test_no_false_completion(self):
        self.assertEqual(readiness(True,None),"pending")
        self.assertEqual(readiness(True,False),"pending")
        self.assertEqual(readiness(True,True),"observed")
        self.assertEqual(readiness(False,True),"denied")
    def test_privacy(self):
        self.assertFalse(display_access(locked=True,auth_required=True,authenticated=True))
        self.assertFalse(display_access(locked=False,auth_required=True,authenticated=None))
        self.assertTrue(display_access(locked=False,auth_required=True,authenticated=True))
        self.assertFalse(display_access(locked=None,auth_required=False,authenticated=False))
    def test_profile(self):
        self.assertEqual(profile_state("performance","balanced")["effective"],"balanced")
        self.assertIsNone(profile_state("performance",None)["effective"])
    def test_single_owner(self):
        self.assertTrue(single_owner(["logind"]))
        for owners in ([],["logind","shell"],[""]):
            self.assertFalse(single_owner(owners))

if __name__=="__main__":
    unittest.main()
