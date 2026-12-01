"""Typed evidence graph integrity; synthetic validation only."""
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1] / "21_EVIDENCE_LIBRARY"

def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

class TypedEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = load("g27-typed-evidence.json")
        cls.routes = {r["component_id"]: r for r in load("g27-component-evidence.json")["components"]}
        cls.sources = {s["id"] for s in load("g27-source-directory.json")["sources"]}

    def test_complete_join(self):
        rows = self.graph["components"]
        self.assertEqual(len(rows), len(self.routes))
        self.assertEqual({r["component_id"] for r in rows}, set(self.routes))
        claims = self.graph["claims"]
        self.assertEqual(len({c["id"] for c in claims}), len(claims))
        for c in claims:
            self.assertIn(c["source_id"], self.sources)
            self.assertTrue(c["locator"])
            self.assertTrue(set(c["components"]) <= set(self.routes))
            self.assertIsNone(c["reference_measurement"])
        for r in rows:
            self.assertEqual(r["visual_ids"], self.routes[r["component_id"]]["visual_ids"])
            self.assertEqual(set(r["claim_ids"]), {c["id"] for c in claims if r["component_id"] in c["components"]})
            self.assertEqual(r["acceptance"], "OPEN")
            self.assertEqual(r["classification"], "PROVISIONAL_REVIEW_REQUIRED")

    def test_counts_and_requirements(self):
        rows = self.graph["components"]
        kinds = ("visual", "behavior", "architecture", "instrumented")
        counts = {k: sum(k in r["required_evidence"] for r in rows) for k in kinds}
        self.assertEqual(counts, self.graph["stats"]["required_evidence_counts"])
        for r in rows:
            self.assertTrue(set(r["required_evidence"]) <= set(kinds))
            if "visual" not in r["required_evidence"]:
                self.assertEqual(r["visual_requirement"], "NOT_PRIMARY_EVIDENCE")
                self.assertFalse(r["visual_ids"])
            else:
                self.assertEqual(r["visual_requirement"], "EDITORIAL_OR_GALLERY_ONLY" if r["visual_ids"] else "MISSING")
            for k in kinds[1:]:
                self.assertEqual(r[k+"_requirement"], "OPEN" if k in r["required_evidence"] else "NOT_PRIMARY_EVIDENCE")
        self.assertEqual(self.graph["stats"]["visual_required_missing"], sum(r["visual_requirement"]=="MISSING" for r in rows))
        self.assertEqual(self.graph["stats"]["visual_not_primary"], sum(r["visual_requirement"]=="NOT_PRIMARY_EVIDENCE" for r in rows))
        self.assertEqual(self.graph["stats"]["components_with_new_claims"], sum(bool(r["claim_ids"]) for r in rows))
        self.assertEqual(self.graph["stats"]["claims"], len(self.graph["claims"]))
        self.assertEqual(self.graph["stats"]["component_count"], len(rows))
        self.assertEqual(self.graph["stats"]["accepted"], 0)

    def test_no_numeric_overclaim(self):
        claims = {c["id"]: c for c in self.graph["claims"]}
        self.assertEqual(claims["g27-14.clear-dimming"]["value"]["value"], 0.35)
        self.assertFalse(claims["g27-14.clear-dimming"]["value"]["mandatory"])
        self.assertFalse(claims["g27-14.m6-battery"]["value"]["comparison_allowed"])
        self.assertIsNone(claims["g27-14.m6-battery"]["value"]["os_build"])
        for c in claims.values():
            self.assertIsNone(c["reference_measurement"])

if __name__ == "__main__":
    unittest.main()
