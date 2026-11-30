import json
import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class FeatureLineageContracts(unittest.TestCase):
    def test_batch_one_evidence_and_scope(self):
        registry = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        claims = {c["id"]: c for c in registry["claims"]}
        sources = {s["id"]: s for s in registry["sources"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as f:
            components = {r["id"] for r in csv.DictReader(f)}
        data = json.loads((ROOT / "20_HISTORICAL_EVOLUTION/feature-lineage-01.json").read_text(encoding="utf-8"))
        self.assertEqual(data["runtime_verified"], False)
        self.assertEqual(len(data["events"]), 25)
        self.assertEqual(len({r["id"] for r in data["events"]}), len(data["events"]))
        for row in data["events"]:
            with self.subTest(event=row["id"]):
                self.assertIn(row["component"], components)
                self.assertIn(row["claim"], claims)
                self.assertIn(row["evidence_kind"], {"training", "preview", "announcement", "review", "release", "retrospective", "guide"})
                self.assertTrue(row["fixture"])
                self.assertIn(row["current_status"], {"documented", "unknown"})
                if row["current_status"] == "documented":
                    self.assertIn(row["current_claim"], claims)
                    self.assertEqual(claims[row["current_claim"]]["status"], "VERIFIED_OFFICIAL")
                else:
                    self.assertIsNone(row["current_claim"])
                for claim_id in filter(None, (row["claim"], row["current_claim"])):
                    for source_id in claims[claim_id]["sources"]:
                        self.assertIn(source_id, sources)
        dashboard = [r for r in data["events"] if r["feature"] == "dashboard-host"]
        self.assertEqual([r["event"] for r in dashboard], ["introduced", "disabled-by-default", "removed"])
        self.assertTrue(any(r["event"] == "returned" for r in data["events"]))
