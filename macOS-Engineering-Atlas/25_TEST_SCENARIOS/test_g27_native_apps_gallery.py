"""Synthetic parser and state-evidence checks. No publisher network access."""
import importlib.util
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("resolver", ROOT/"21_EVIDENCE_LIBRARY/resolve_g27_gallery.py")
resolver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resolver)

def entry(label):
    return {"id": "fixture", "selector": label, "access": "GALLERY_LABEL_ONLY"}

class GalleryTests(unittest.TestCase):
    def test_exact_caption_preserves_link(self):
        html = '<figure><a href="/files/real.png"><img src="/files/thumb.png"></a><figcaption>Finder: <b>Search</b></figcaption></figure>'
        row = resolver.resolve(html, [entry("Finder: Search")])[0]
        self.assertEqual(row["status"], "PUBLISHER_URL_CANDIDATE")
        self.assertEqual(row["candidates"], [{"url":"https://512pixels.net/files/real.png","relation":"ENCLOSING_LINK"}])
        self.assertFalse(row["verified"])
        self.assertIsNone(row["sha256"])

    def test_no_fuzzy_matching(self):
        html = '<figure><img alt="Finder: Search" src="/a.png"></figure>'
        self.assertEqual(resolver.resolve(html,[entry("Finder")])[0]["status"],"UNRESOLVED")

    def test_multiple_candidates_never_select(self):
        html = '<img alt="Finder" src="/one.png"><img alt="Finder" src="/two.png">'
        self.assertEqual(resolver.resolve(html,[entry("Finder")])[0]["status"],"AMBIGUOUS")

    def test_non_image_link_and_unsafe_scheme(self):
        html = '<a href="/article"><img alt="Desktop" src="javascript:foo"></a>'
        self.assertEqual(resolver.resolve(html,[entry("Desktop")])[0]["status"],"UNRESOLVED")

    def test_multiple_images_caption_not_enough(self):
        html = '<figure><img src="/one.png"><img src="/two.png"><figcaption>Desktop</figcaption></figure>'
        self.assertEqual(resolver.resolve(html,[entry("Desktop")])[0]["status"],"UNRESOLVED")

    def test_rendered_variant_not_original(self):
        html = '<img alt="Desktop" data-src="/thumb.png">'
        row = resolver.resolve(html,[entry("Desktop")])[0]
        self.assertEqual(row["candidates"][0]["relation"],"RENDERED_VARIANT")
        self.assertFalse(row["calibrated"])

class StateDeltaTests(unittest.TestCase):
    def test_scope_and_join(self):
        import csv
        with (ROOT/"28_COVERAGE_MATRIX/components.csv").open(encoding="utf-8") as f:
            ids={r["id"] for r in csv.DictReader(f)}
        d=json.loads((ROOT/"21_EVIDENCE_LIBRARY/g27-native-app-state-delta.json").read_text(encoding="utf-8"))
        sources={s["id"] for s in d["sources"]}
        self.assertEqual(len(sources),len(d["sources"]))
        self.assertEqual(len({r["id"] for r in d["fixtures"]}),len(d["fixtures"]))
        for row in d["fixtures"]:
            self.assertIn(row["component_id"],ids)
            self.assertIn(row["source_id"],sources)
            self.assertEqual(row["acceptance"],"OPEN")
            self.assertIsNone(row["measurement"])
        for row in d["discovery_candidates"]:
            if row["status"] == "MIGRATED_TO_CANONICAL_CATALOG":
                self.assertIn(row["id"],ids)
                self.assertTrue((ROOT/row["canonical_record"]).is_file())
            else:
                self.assertEqual(row["status"],"DISCOVERY_CANDIDATE_NOT_IN_CATALOG")
                self.assertNotIn(row["id"],ids)
            self.assertEqual(row["acceptance"],"OPEN")
        for row in d["media_candidates"]:
            self.assertIn(row["component_id"],ids)
            self.assertIn(row["source_id"],sources)
            self.assertFalse(row["calibrated"])
            self.assertIsNone(row["sha256"])
            self.assertEqual(row["status"],"URL_FROM_PUBLISHER_FETCH_FAILED")
        self.assertEqual(d["stats"]["fixtures"],len(d["fixtures"]))
        self.assertEqual(d["stats"]["covered_components"],len({r["component_id"] for r in d["fixtures"]}))
        self.assertEqual(d["stats"]["executed_runtime_tests"],0)

if __name__ == "__main__":
    unittest.main()
