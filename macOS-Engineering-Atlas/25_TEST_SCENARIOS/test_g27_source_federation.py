"""Verify source-federation referential integrity; no network or runtime measurement."""
import csv
import json
import pathlib
import unittest
from urllib.parse import urlsplit
ROOT=pathlib.Path(__file__).resolve().parents[1]
BASE=ROOT/"21_EVIDENCE_LIBRARY"

def read(name):
    return json.loads((BASE/name).read_text(encoding="utf-8"))

class SourceFederation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources=read("g27-source-directory.json")["sources"]
        cls.visuals=read("g27-visual-links.json")["visuals"]
        cls.mapping=read("g27-component-evidence.json")
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as f:
            cls.catalog={r["id"]:r["record"] for r in csv.DictReader(f)}

    def test_source_ids(self):
        ids=[r["id"] for r in self.sources]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all(urlsplit(r["url"]).scheme=="https" for r in self.sources))
        self.assertTrue(all(r["access"] in {"DIRECT_TEXT","INDEXED","INDEXED_429","UNVERIFIED_ROUTE","LINK_ONLY","DIRECT_IMAGE_INSPECTED","GITHUB_BLOB_PATH_VERIFIED"} for r in self.sources))

    def test_visual_metadata(self):
        ids=[r["id"] for r in self.visuals]
        self.assertEqual(len(ids),len(set(ids)))
        sources={r["id"] for r in self.sources}
        for v in self.visuals:
            self.assertIn(v["source_id"],sources)
            self.assertTrue(set(v["components"])<=self.catalog.keys())
            self.assertFalse(v["calibrated"])
            self.assertEqual(urlsplit(v["url"]).scheme,"https")
            if v["access"]=="GALLERY_LABEL_ONLY":
                self.assertIsNone(v["direct_media_url"])
                self.assertTrue(v["selector"])
            else:
                self.assertEqual(v["access"],"DIRECT_IMAGE_INSPECTED")
                self.assertIsNone(v["sha256"])
                self.assertIsNone(v["native_dimensions"])

    def test_complete_join_and_no_false_acceptance(self):
        rows=self.mapping["components"]
        sources={r["id"] for r in self.sources}
        self.assertEqual(len(rows),len(self.catalog))
        self.assertEqual({r["component_id"] for r in rows},self.catalog.keys())
        for row in rows:
            id=row["component_id"]
            self.assertEqual(row["record"],self.catalog[id])
            self.assertTrue((ROOT/row["record"]).is_file())
            self.assertTrue(set(row["discovery_sources"])<=sources)
            expected=[v for v in self.visuals if id in v["components"]]
            self.assertEqual(set(row["visual_ids"]),{v["id"] for v in expected})
            expected_status="DIRECT_EDITORIAL_IMAGE" if any(v["access"]=="DIRECT_IMAGE_INSPECTED" for v in expected) else "GALLERY_SELECTOR_ONLY" if expected else "NO_COMPONENT_IMAGE_YET"
            self.assertEqual(row["visual_status"],expected_status)
            self.assertEqual(row["reference_build_capture"],"MISSING")
            self.assertEqual(row["behavior_measurement"],"OPEN")
            self.assertEqual(row["implementation_acceptance"],"OPEN")
            expected_audit="DIRECT_EDITORIAL_IMAGE_UNCALIBRATED" if any(v["access"]=="DIRECT_IMAGE_INSPECTED" for v in expected) else "OFFICIAL_UI_KIT_PREVIEW_ONLY" if "apple-macos27-ui-kit-preview" in row["reference_assets"] else "EXTRACTED_ICON_PREVIEW_LINK_ONLY" if any(x.startswith("icon-") for x in row["reference_assets"]) else "UNVERIFIED_GALLERY_ROUTE_ONLY" if any(v["source_id"]=="gallery" for v in expected) else "MISSING"
            self.assertEqual(row["visual_audit_status"],expected_audit)

    def test_recount(self):
        rows=self.mapping["components"]
        actual=dict(sources=len(self.sources),direct_images=sum(v["access"]=="DIRECT_IMAGE_INSPECTED" for v in self.visuals),gallery_selectors=sum(v["access"]=="GALLERY_LABEL_ONLY" for v in self.visuals),components=len(rows),component_direct=sum(r["visual_audit_status"]=="DIRECT_EDITORIAL_IMAGE_UNCALIBRATED" for r in rows),component_gallery=sum(r["visual_audit_status"]=="UNVERIFIED_GALLERY_ROUTE_ONLY" for r in rows),component_missing=sum(r["visual_audit_status"]=="MISSING" for r in rows),gallery_selectors_verified=sum(v.get("route_verification")=="VERIFIED" for v in self.visuals if v["source_id"]=="gallery"),gallery_selectors_unverified=sum(v.get("route_verification")=="UNVERIFIED" for v in self.visuals if v["source_id"]=="gallery"),component_gallery_verified=0,component_gallery_unverified=sum(r["visual_audit_status"]=="UNVERIFIED_GALLERY_ROUTE_ONLY" for r in rows),new_reference_assets=4,component_reference_only=sum(r["visual_audit_status"] in {"OFFICIAL_UI_KIT_PREVIEW_ONLY","EXTRACTED_ICON_PREVIEW_LINK_ONLY"} for r in rows))
        self.assertEqual(self.mapping["stats"],actual)

if __name__=="__main__":
    unittest.main()
