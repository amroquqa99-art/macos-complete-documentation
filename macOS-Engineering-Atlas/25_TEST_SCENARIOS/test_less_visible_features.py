import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class LessVisibleFeatureContracts(unittest.TestCase):
    def test_evidence_context_and_unexecuted_fixtures(self):
        registry = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        claims = {c["id"]: c for c in registry["claims"]}
        sources = {s["id"] for s in registry["sources"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as stream:
            components = {c["id"] for c in csv.DictReader(stream)}
        data = json.loads((ROOT / "20_HISTORICAL_EVOLUTION/feature-lineage-04.json").read_text(encoding="utf-8"))
        self.assertFalse(data["runtime_verified"])
        self.assertEqual(len(data["events"]), 22)
        self.assertEqual(len({e["id"] for e in data["events"]}), 22)
        self.assertEqual(len({e["claim"] for e in data["events"]}), 22)
        for e in data["events"]:
            with self.subTest(event=e["id"]):
                self.assertIn(e["component"], components)
                self.assertIn(e["claim"], claims)
                self.assertTrue(e["scope"])
                self.assertTrue(e["precondition"])
                self.assertTrue(e["fixture"])
                self.assertEqual(e["runtime_status"], "NOT_RUN")
                claim = claims[e["claim"]]
                self.assertTrue(claim["locator"])
                self.assertTrue(claim["sources"])
                self.assertLessEqual(set(claim["sources"]), sources)
                if "review" in e["scope"]:
                    self.assertEqual(claim["status"], "SUPPORTED_SECONDARY")
                else:
                    self.assertEqual(claim["status"], "VERIFIED_OFFICIAL")
