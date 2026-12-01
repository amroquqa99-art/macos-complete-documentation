"""G27-18 visual reference, route audit and measurement-contract integrity."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "21_EVIDENCE_LIBRARY"
TOKENS = ROOT / "23_DESIGN_TOKENS"

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def csv_rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

class VisualMeasurementAudit(unittest.TestCase):
    def test_exact_image_registry(self):
        registry = load("23_DESIGN_TOKENS/g27-18-visual-reference-registry.json")
        sources = {x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        self.assertEqual(len(registry["assets"]), 19)
        self.assertEqual(registry["stats"]["existing_editorial_direct_images"], 15)
        self.assertEqual(registry["stats"]["new_reference_image_links"], 4)
        for asset in registry["assets"]:
            self.assertTrue(asset["url"].startswith("https://"))
            self.assertIn(asset["source_id"], sources)
            self.assertFalse(asset["calibrated"])
            self.assertIsNone(asset["sha256"])
        apple = next(x for x in registry["assets"] if x["id"] == "apple-macos27-ui-kit-preview")
        self.assertEqual(apple["evidence_class"], "OFFICIAL_UI_KIT_PREVIEW")
        self.assertIn("not a live OS screenshot", apple["release_scope"])
        self.assertEqual(registry["gallery_audit"]["affected_selector_count"], 156)
        self.assertEqual(registry["gallery_audit"]["verified_gallery_images"], 0)

    def test_legacy_gallery_route_is_not_evidence(self):
        links = load("21_EVIDENCE_LIBRARY/g27-visual-links.json")
        directory = load("21_EVIDENCE_LIBRARY/g27-source-directory.json")
        gallery = [x for x in links["visuals"] if x["source_id"] == "gallery"]
        self.assertEqual(len(gallery), 156)
        self.assertTrue(all(x["access"] == "GALLERY_LABEL_ONLY" for x in gallery))
        self.assertTrue(all(x["route_verification"] == "UNVERIFIED" for x in gallery))
        self.assertEqual(links["route_audit"]["resolved_binary_count"], 0)
        self.assertEqual(links["route_audit"]["latest_visible_release"], "macOS 26 Tahoe")
        self.assertEqual(next(x for x in directory["sources"] if x["id"] == "gallery")["access"], "UNVERIFIED_ROUTE")

    def test_project_suitability_and_license_conflict(self):
        registry = load("23_DESIGN_TOKENS/g27-18-visual-reference-registry.json")
        projects = {x["id"]: x for x in registry["project_assessments"]}
        self.assertEqual(projects["apple-design-system"]["status"], "DISCOVERY_INDEX_ONLY_LICENSE_REVIEW_REQUIRED")
        self.assertTrue(any("LICENSE says ORA 2.3" in x for x in projects["apple-design-system"]["risks"]))
        self.assertEqual(projects["512pixels"]["status"], "HISTORICAL_ARCHIVE_ONLY")
        self.assertEqual(projects["pyguitest"]["status"], "POTENTIAL_CROSS_PLATFORM_TEST_HARNESS_BETA")
        self.assertEqual(projects["naturo"]["status"], "NOT_SUITABLE_CURRENTLY")
        self.assertEqual(projects["visual-regression-scanner"]["status"], "WEB_ONLY")

    def test_measurement_fixtures_and_values(self):
        protocol = load("23_DESIGN_TOKENS/g27-18-measurement-protocol.json")
        self.assertEqual(len(protocol["fixtures"]), 45)
        self.assertEqual(protocol["stats"]["fixtures"], 45)
        self.assertEqual(protocol["stats"]["executed_reference"], 0)
        self.assertEqual(protocol["stats"]["executed_target"], 0)
        self.assertEqual(protocol["stats"]["accepted"], 0)
        for fixture in protocol["fixtures"]:
            self.assertEqual(fixture["acceptance"], "OPEN")
            for key in ("reference_capture", "target_capture", "geometry", "color_samples", "motion_trace", "measurement"):
                self.assertIsNone(fixture[key])
        self.assertEqual(protocol["typography_reference"]["default_size_pt"], 13)
        self.assertEqual(protocol["typography_reference"]["minimum_size_pt"], 10)
        self.assertEqual(len(protocol["typography_reference"]["styles"]), 11)
        self.assertEqual(protocol["backing_scale_reference"]["high_resolution_scaled_mode"], 2.0)
        self.assertEqual(protocol["backing_scale_reference"]["other_modes"], 1.0)

    def test_sources_claims_relations_and_component_docs(self):
        source_registry = load("SOURCES.json")
        source_ids = {x["id"] for x in source_registry["sources"]}
        claims = {x["id"]: x for x in source_registry["claims"]}
        typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        catalog = {x["id"]: x["record"] for x in csv_rows("28_COVERAGE_MATRIX/components.csv")}
        relations = {(x["source_component"], x["target_claim"], x["target_family"])
                     for x in csv_rows("28_COVERAGE_MATRIX/relations.csv")}
        g27claims = [x for x in typed["claims"] if x["id"].startswith("g27-18.")]
        self.assertEqual(len(g27claims), 15)
        for claim in g27claims:
            self.assertIn(claim["id"], claims)
            for source in claims[claim["id"]]["sources"]:
                self.assertIn(source, source_ids)
            for component in claim["components"]:
                self.assertIn((component, claim["id"], "g27-18"), relations)
                self.assertIn(claim["id"], (ROOT / catalog[component]).read_text(encoding="utf-8"))
        self.assertEqual(len(source_registry["sources"]), len(source_ids))
        self.assertEqual(len(source_registry["claims"]), len(claims))
        self.assertEqual(len(relations), len(csv_rows("28_COVERAGE_MATRIX/relations.csv")))

    def test_visual_status_override_and_counts(self):
        graph = load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")
        typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        counts = typed["stats"]["visual_evidence_status_counts"]
        for status in {x["visual_evidence_status"] for x in typed["components"]}:
            self.assertEqual(counts.get(status, 0), sum(x["visual_evidence_status"] == status for x in typed["components"]))
        source_dir = load("21_EVIDENCE_LIBRARY/g27-source-directory.json")
        visuals = load("21_EVIDENCE_LIBRARY/g27-visual-links.json")["visuals"]
        gallery = [x for x in visuals if x["source_id"] == "gallery"]
        self.assertEqual(graph["stats"]["sources"], len(source_dir["sources"]))
        self.assertEqual(graph["stats"]["gallery_selectors_verified"], sum(x.get("route_verification") == "VERIFIED" for x in gallery))
        self.assertEqual(graph["stats"]["gallery_selectors_unverified"], sum(x.get("route_verification") == "UNVERIFIED" for x in gallery))
        self.assertEqual(graph["stats"]["component_reference_only"], sum(x["visual_evidence_status"] in {"OFFICIAL_UI_KIT_PREVIEW_ONLY","EXTRACTED_ICON_PREVIEW_LINK_ONLY"} for x in typed["components"]))
        self.assertEqual(sum(counts.values()), len(graph["components"]))

if __name__ == "__main__":
    unittest.main()
