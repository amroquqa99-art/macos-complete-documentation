"""G27-23 native app research joins and no-false-measurement checks."""
import csv
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
def read_csv(path):
    with (ROOT/path).open(encoding="utf-8",newline="") as stream:
        return list(csv.DictReader(stream))

class G2723NativeAppContracts(unittest.TestCase):
    def test_registry_counts_and_baseline(self):
        contract=load("23_DESIGN_TOKENS/g27-23-native-app-contracts.json")
        self.assertEqual(contract["baseline"]["build"],"26B131")
        self.assertEqual(contract["stats"]["source_routes_added"],30)
        self.assertEqual(contract["stats"]["global_source_bridges"],1)
        self.assertEqual(contract["stats"]["claims_added"],28)
        self.assertEqual(contract["stats"]["visual_references_added"],12)
        self.assertEqual(len(contract["fixtures"]),68)
        self.assertEqual(contract["stats"]["reference_capture_executed"],0)
        self.assertEqual(contract["stats"]["target_capture_executed"],0)
        self.assertEqual(contract["stats"]["accepted"],0)

    def test_source_claim_component_joins(self):
        contract=load("23_DESIGN_TOKENS/g27-23-native-app-contracts.json")
        global_registry=load("SOURCES.json")
        source_ids={x["id"] for x in global_registry["sources"]}
        global_claims={x["id"]:x for x in global_registry["claims"]}
        typed=load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        typed_claims={x["id"]:x for x in typed["claims"]}
        catalog={x["id"]:x["record"] for x in read_csv("28_COVERAGE_MATRIX/components.csv")}
        relations={(x["source_component"],x["target_claim"],x["target_family"]) for x in read_csv("28_COVERAGE_MATRIX/relations.csv")}
        for claim in contract["feature_contracts"]:
            self.assertIn(claim["id"],global_claims)
            self.assertIn(claim["id"],typed_claims)
            for source_id in global_claims[claim["id"]]["sources"]:
                self.assertIn(source_id,source_ids)
            for component_id in claim["components"]:
                self.assertIn(component_id,catalog)
                self.assertIn((component_id,claim["id"],"g27-23"),relations)
                self.assertIn(claim["id"],(ROOT/catalog[component_id]).read_text(encoding="utf-8"))

    def test_exact_images_are_scoped_not_calibrated(self):
        contract=load("23_DESIGN_TOKENS/g27-23-native-app-contracts.json")
        links=load("21_EVIDENCE_LIBRARY/g27-visual-links.json")
        directory={x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        indexed={x["id"]:x for x in links["visuals"]}
        self.assertEqual(len(contract["visual_references"]),12)
        for image in contract["visual_references"]:
            self.assertTrue(image["url"].startswith("https://"))
            self.assertIn(image["source_id"],directory)
            self.assertFalse(image["calibrated"])
            self.assertIsNone(image["sha256"])
            self.assertEqual(image["access"],"DIRECT_IMAGE_INSPECTED")
            self.assertEqual(indexed[image["id"]]["url"],image["url"])
            self.assertTrue(image["release_scope"])
        self.assertTrue(any(x["evidence_class"].startswith("OFFICIAL") for x in contract["visual_references"]))
        self.assertTrue(any(x["evidence_class"].startswith("INDEPENDENT") for x in contract["visual_references"]))

    def test_fixtures_remain_open(self):
        contract=load("23_DESIGN_TOKENS/g27-23-native-app-contracts.json")
        self.assertEqual(len(contract["fixtures"]),68)
        self.assertEqual({x["surface"] for x in contract["fixtures"]},{"finder","safari","mail","calendar","notes","photos","preview","activity-monitor","cross-app"})
        for fixture in contract["fixtures"]:
            self.assertEqual(fixture["acceptance"],"OPEN")
            self.assertIsNone(fixture["reference_capture"])
            self.assertIsNone(fixture["target_capture"])
            self.assertIsNone(fixture["measurement"])
        self.assertTrue(any("two or more" in x for x in contract["known_unknowns"]))

if __name__=="__main__":
    unittest.main()
