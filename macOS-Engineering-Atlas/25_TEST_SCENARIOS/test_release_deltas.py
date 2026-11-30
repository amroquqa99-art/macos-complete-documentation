import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ReleaseDeltaContracts(unittest.TestCase):
    def test_release_deltas_have_scope_and_evidence(self):
        registry = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        claims = {c["id"]: c for c in registry["claims"]}
        sources = {s["id"] for s in registry["sources"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as stream:
            components = {c["id"] for c in csv.DictReader(stream)}
        batch = json.loads((ROOT / "20_HISTORICAL_EVOLUTION/feature-lineage-05.json").read_text(encoding="utf-8"))
        self.assertFalse(batch["runtime_verified"])
        rows = batch["events"]
        self.assertEqual(len(rows), 26)
        self.assertEqual(len({e["id"] for e in rows}), len(rows))
        self.assertEqual(len({e["claim"] for e in rows}), len(rows))
        for e in rows:
            with self.subTest(event=e["id"]):
                self.assertIn(e["component"], components)
                self.assertIn(e["claim"], claims)
                self.assertTrue(e["fixture"])
                self.assertEqual(e["runtime_status"], "NOT_RUN")
                self.assertEqual(e["current_reference_status"], "UNKNOWN")
                claim = claims[e["claim"]]
                self.assertTrue(claim["sources"])
                self.assertLessEqual(set(claim["sources"]), sources)
                if e["evidence_kind"] == "contemporary-report":
                    self.assertEqual(claim["status"], "SUPPORTED_SECONDARY")
                else:
                    self.assertEqual(claim["status"], "VERIFIED_OFFICIAL")
                if e["evidence_kind"] == "point-release-notes":
                    self.assertGreaterEqual(len(e["release"].split(".")), 2)
        universal = [e for e in rows if e["component"] == "ecosystem.universal-control"]
        self.assertEqual([(e["release"], e["event"]) for e in universal],
                         [("12", "announced-deferred"), ("12.3", "introduced-beta")])
