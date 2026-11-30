import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TransitionLineageContracts(unittest.TestCase):
    def test_scoped_events(self):
        registry = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        claims = {x["id"]: x for x in registry["claims"]}
        sources = {x["id"] for x in registry["sources"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as stream:
            components = {x["id"] for x in csv.DictReader(stream)}
        batch = json.loads((ROOT / "20_HISTORICAL_EVOLUTION/feature-lineage-03.json").read_text(encoding="utf-8"))
        self.assertFalse(batch["runtime_verified"])
        self.assertEqual(len(batch["events"]), 20)
        self.assertEqual(len({x["id"] for x in batch["events"]}), 20)
        for e in batch["events"]:
            with self.subTest(event=e["id"]):
                self.assertIn(e["component"], components)
                self.assertTrue(e["fixture"])
                self.assertTrue(e["release"])
                self.assertIn(e["claim"], claims)
                self.assertTrue(claims[e["claim"]]["sources"])
                self.assertLessEqual(set(claims[e["claim"]]["sources"]), sources)
                if e["current_claim"] is None:
                    self.assertEqual(e["current_relation"], "unknown")
                else:
                    self.assertIn(e["current_claim"], claims)
                    self.assertEqual(e["current_relation"], "related-or-contrast")
        kinds = {e["evidence_kind"] for e in batch["events"]}
        self.assertTrue({"reported-plan", "reported-experience", "announcement", "release"} <= kinds)
