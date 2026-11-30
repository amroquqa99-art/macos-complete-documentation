import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ClassicLineageContracts(unittest.TestCase):
    def test_evidence_links_and_scope(self):
        registry = json.loads((ROOT / "SOURCES.json").read_text())
        claims = {c["id"]: c for c in registry["claims"]}
        sources = {s["id"] for s in registry["sources"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open() as stream:
            catalog = {r["id"] for r in csv.DictReader(stream)}
        data = json.loads((ROOT / "20_HISTORICAL_EVOLUTION/feature-lineage-02.json").read_text())
        self.assertFalse(data["runtime_verified"])
        self.assertFalse(data["era_complete"])
        self.assertEqual(len(data["events"]), 24)
        self.assertEqual(len({r["id"] for r in data["events"]}), 24)
        for r in data["events"]:
            with self.subTest(event=r["id"]):
                self.assertIn(r["component"], catalog)
                self.assertTrue(r["fixture"])
                self.assertIn(r["claim"], claims)
                self.assertTrue(set(claims[r["claim"]]["sources"]) <= sources)
                if r["current_claim"]:
                    self.assertEqual(r["current_relation"], "related-or-contrast")
                    self.assertEqual(claims[r["current_claim"]]["status"], "VERIFIED_OFFICIAL")
                else:
                    self.assertEqual(r["current_relation"], "unresolved")
        spring = [r for r in data["events"] if r["feature"] == "spring-loading-current"]
        self.assertEqual(len(spring), 1)
        self.assertEqual(spring[0]["release"], "27 (2026)")
