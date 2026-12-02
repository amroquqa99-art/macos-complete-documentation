"""G27-22 Continuity/iCloud source, claim, image and fixture integrity."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class ContinuityICloudContracts(unittest.TestCase):
    def test_source_and_claim_registry(self):
        sources = load("SOURCES.json")
        directory = load("21_EVIDENCE_LIBRARY/g27-source-directory.json")
        source_ids = {x["id"] for x in sources["sources"]}
        directory_ids = {x["id"] for x in directory["sources"]}
        new_sources = [x for x in sources["sources"] if x["id"].startswith("g27-22.")]
        new_claims = [x for x in sources["claims"] if x["id"].startswith("g27-22.")]
        self.assertEqual(len(new_sources), 29)
        self.assertEqual(len(new_claims), 51)
        self.assertTrue({x["id"] for x in new_sources} <= directory_ids)
        for claim in new_claims:
            self.assertTrue(claim["sources"])
            self.assertTrue(set(claim["sources"]) <= source_ids)
            self.assertIn(claim["status"], {"VERIFIED_OFFICIAL", "SUPPORTED_SECONDARY"})
        self.assertTrue({x["id"] for x in new_sources} <= directory_ids)
        self.assertGreaterEqual(len(directory["sources"]), 242)

    def test_typed_claims_and_component_relations(self):
        typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        graph = load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as f:
            catalog = {r["id"]: r["record"] for r in __import__("csv").DictReader(f)}
        with (ROOT / "28_COVERAGE_MATRIX/relations.csv").open(encoding="utf-8") as f:
            relations = {(r["source_component"], r["target_claim"], r["target_family"]) for r in __import__("csv").DictReader(f)}
        new_claims = [x for x in typed["claims"] if x["id"].startswith("g27-22.")]
        self.assertEqual(len(new_claims), 51)
        source_ids = {x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        for claim in new_claims:
            self.assertIn(claim["source_id"], source_ids)
            self.assertTrue(claim["components"])
            for component in claim["components"]:
                self.assertIn(component, catalog)
                self.assertIn((component, claim["id"], "g27-22"), relations)
                text = (ROOT / catalog[component]).read_text(encoding="utf-8")
                self.assertIn(claim["id"], text)
        self.assertEqual(graph["stats"]["sources"], len(load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]))

    def test_visual_reference_provenance(self):
        contract = load("23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json")
        source_ids = {x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        self.assertEqual(len(contract["visual_references"]), 16)
        for asset in contract["visual_references"]:
            self.assertTrue(asset["url"].startswith("https://"))
            self.assertIn(asset["source_id"], source_ids)
            self.assertFalse(asset["calibrated"])
            self.assertIsNone(asset["sha256"])
            self.assertTrue(asset["release_scope"])
        by_id = {x["id"]: x for x in contract["visual_references"]}
        self.assertIn("macOS 27", by_id["sidecar-touch-g27"]["release_scope"])
        self.assertIn("macOS 27", by_id["iphone-mirroring-g27"]["release_scope"])
        self.assertIn("macOS Sequoia 15", by_id["sidecar-macos15-hero"]["release_scope"])
        self.assertIn("macOS Tahoe 26", by_id["icloud-settings-tahoe26"]["release_scope"])

    def test_fixture_count_and_no_fabricated_measurements(self):
        contract = load("23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json")
        self.assertEqual(len(contract["fixtures"]), 84)
        self.assertEqual(contract["stats"]["fixtures"], 84)
        self.assertEqual(contract["stats"]["reference_capture_executed"], 0)
        self.assertEqual(contract["stats"]["target_capture_executed"], 0)
        self.assertEqual(contract["stats"]["accepted"], 0)
        for fixture in contract["fixtures"]:
            self.assertEqual(fixture["acceptance"], "OPEN")
            for key in ("reference_capture", "target_capture", "geometry", "interaction_trace", "measurement"):
                self.assertIsNone(fixture[key])

    def test_release_delta_and_feature_boundaries(self):
        contract = load("23_DESIGN_TOKENS/g27-22-continuity-icloud-contracts.json")
        deltas = {x["id"]: x for x in contract["macos27_deltas"]}
        self.assertIn("sidecar-direct-touch", deltas)
        self.assertIn("iphone-mirroring-resize", deltas)
        self.assertEqual(deltas["airdrop-code"]["status"], "inherited macOS 26.2+ behavior")
        self.assertIn("iPad", contract["feature_contracts"]["sidecar"]["topology"])
        self.assertIn("each device retains its own screen", contract["feature_contracts"]["universal_control"]["display_semantics"])
        self.assertIn("30 days", contract["feature_contracts"]["airdrop"]["unknown_sender"])
        self.assertIn("Remove Download", contract["feature_contracts"]["icloud_drive"]["storage"])

if __name__ == "__main__":
    unittest.main()
