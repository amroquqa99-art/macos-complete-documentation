"""Control fixture integrity and independent ordinary-button policy tests."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def dispatch(events):
    """Proposed one-shot control, not an AppKit implementation."""
    armed = None
    inside = False
    current = "a"
    enabled = True
    count = 0
    for event in events:
        if event == "press" and enabled and current is not None:
            armed, inside = current, True
        elif event == "leave":
            inside = False
        elif event == "enter":
            inside = True
        elif event == "remove":
            current, armed = None, None
        elif event == "replace":
            current, armed = "b", None
        elif event == "disable":
            enabled, armed = False, None
        elif event == "release":
            if armed is not None and armed == current and inside and enabled:
                count += 1
            armed = None
    return count

class Microstates(unittest.TestCase):
    def test_graph(self):
        d = load("23_DESIGN_TOKENS/g27-control-microstates.json")
        control_ids = {r["id"] for r in load("23_DESIGN_TOKENS/g27-control-contracts.json")["controls"]}
        registry = load("SOURCES.json")
        claims = {c["id"]: c for c in registry["claims"]}
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as f:
            catalog = {r["id"]: r["record"] for r in csv.DictReader(f)}
        self.assertEqual(len(d["claims"]), len({r["id"] for r in d["claims"]}))
        self.assertEqual(len(d["fixtures"]), len({r["id"] for r in d["fixtures"]}))
        for c in d["claims"]:
            self.assertIn(c["source_id"], claims[c["id"]]["sources"])
            self.assertIsNone(c["reference_measurement"])
            for id in c["components"]:
                self.assertIn(c["id"], (ROOT/catalog[id]).read_text(encoding="utf-8"))
        for f in d["fixtures"]:
            self.assertIn(f["control_id"], control_ids)
            self.assertEqual(f["acceptance"], "OPEN")
            for key in ("reference_observation", "reference_geometry", "reference_timing"):
                self.assertIsNone(f[key])
        self.assertEqual(d["stats"]["claims"], len(d["claims"]))
        self.assertEqual(d["stats"]["fixtures"], len(d["fixtures"]))
        self.assertEqual(d["stats"]["components"], len({id for c in d["claims"] for id in c["components"]}))
        self.assertEqual(d["stats"]["controls"], len({f["control_id"] for f in d["fixtures"]}))
        self.assertEqual(d["stats"]["executed_reference"], 0)

    def test_release_and_repeat(self):
        self.assertEqual(dispatch(["press", "release", "release"]), 1)

    def test_outside_release(self):
        self.assertEqual(dispatch(["press", "leave", "release"]), 0)

    def test_reentry(self):
        self.assertEqual(dispatch(["press", "leave", "enter", "release"]), 1)

    def test_stale_target(self):
        for mutation in ("remove", "replace", "disable"):
            self.assertEqual(dispatch(["press", mutation, "release"]), 0)

    def test_hover_not_activation(self):
        self.assertEqual(dispatch(["enter", "leave", "release"]), 0)

if __name__ == "__main__":
    unittest.main()
