"""Inventory migration integrity; no clean-install or runtime assertion."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "21_EVIDENCE_LIBRARY"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def rows(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

class NativeInventory(unittest.TestCase):
    def test_records_and_scope(self):
        inventory = load(BASE / "g27-native-inventory.json")["records"]
        catalog = {r["id"]: r for r in rows(ROOT / "28_COVERAGE_MATRIX/components.csv")}
        queue = {r["component_id"]: r for r in rows(ROOT / "G27_EXPERIENCE_QUEUE.csv")}
        routes = {r["component_id"]: r for r in load(BASE / "g27-component-evidence.json")["components"]}
        typed = {r["component_id"]: r for r in load(BASE / "g27-typed-evidence.json")["components"]}
        claims = {r["id"]: r for r in load(ROOT / "SOURCES.json")["claims"]}
        self.assertEqual(len(inventory), len({r["id"] for r in inventory}))
        self.assertEqual(set(catalog), set(queue))
        for r in inventory:
            id = r["id"]
            self.assertEqual(catalog[id]["record"], r["record"])
            self.assertEqual(queue[id]["record"], r["record"])
            self.assertEqual(queue[id]["priority"], r["priority"])
            self.assertEqual(queue[id]["acceptance_state"], "OPEN")
            self.assertEqual(routes[id]["availability"], r["availability"])
            self.assertEqual(typed[id]["availability"], r["availability"])
            self.assertFalse(r["installation_verified"])
            self.assertEqual(r["acceptance"], "OPEN")
            self.assertIn(r["source_id"], claims[r["claim_id"]]["sources"])
            self.assertIn(r["claim_id"], typed[id]["claim_ids"])
            self.assertTrue((ROOT / r["record"]).is_file())

    def test_legacy_and_optional_are_distinguished(self):
        inventory = {r["id"]: r for r in load(BASE / "g27-native-inventory.json")["records"]}
        self.assertEqual(inventory["app.airport-utility"]["availability"], "LEGACY_UPGRADE_RETAINED")
        self.assertEqual(inventory["app.boot-camp-assistant"]["availability"], "LEGACY_INTEL_ONLY")
        for name in ("imovie", "garageband", "pages", "numbers", "keynote"):
            self.assertEqual(inventory["app."+name]["availability"], "OPTIONAL_APP")
        self.assertEqual(inventory["app.phone"]["availability"], "CURRENT_GUIDE_LISTED")
        self.assertNotIn("app.iphone-mirroring", inventory)
        self.assertIn("ecosystem.iphone-mirroring", {r["id"] for r in rows(ROOT/"28_COVERAGE_MATRIX/components.csv")})

    def test_stickies_gallery_is_not_verified_binary(self):
        visual = [v for v in load(BASE/"g27-visual-links.json")["visuals"] if v["id"] == "gallery-stickies"]
        self.assertEqual(len(visual), 1)
        self.assertEqual(visual[0]["components"], ["app.stickies"])
        self.assertEqual(visual[0]["access"], "GALLERY_LABEL_ONLY")
        self.assertIsNone(visual[0]["direct_media_url"])
        self.assertFalse(visual[0]["calibrated"])

if __name__ == "__main__":
    unittest.main()
