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
        self.assertTrue(all(r["access"] in {"DIRECT_TEXT","INDEXED","INDEXED_429"} for r in self.sources))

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

    def test_recount(self):
        rows=self.mapping["components"]
        actual=dict(sources=len(self.sources),direct_images=sum(v["access"]=="DIRECT_IMAGE_INSPECTED" for v in self.visuals),gallery_selectors=sum(v["access"]=="GALLERY_LABEL_ONLY" for v in self.visuals),components=len(rows),component_direct=sum(r["visual_status"]=="DIRECT_EDITORIAL_IMAGE" for r in rows),component_gallery=sum(r["visual_status"]=="GALLERY_SELECTOR_ONLY" for r in rows),component_missing=sum(r["visual_status"]=="NO_COMPONENT_IMAGE_YET" for r in rows))
        self.assertEqual(self.mapping["stats"],actual)

if __name__=="__main__":
    unittest.main()
