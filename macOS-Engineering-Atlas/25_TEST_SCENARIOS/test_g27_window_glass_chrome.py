"""G27-19 window, toolbar, sidebar and Liquid Glass contract integrity."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def rows(path):
    with (ROOT/path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

class WindowGlassChrome(unittest.TestCase):
    def test_fixtures_are_unexecuted(self):
        contract = load("23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json")
        self.assertEqual(len(contract["fixtures"]), 44)
        self.assertEqual(contract["stats"]["fixtures"], 44)
        self.assertEqual(contract["stats"]["executed_reference"], 0)
        self.assertEqual(contract["stats"]["executed_target"], 0)
        self.assertEqual(contract["stats"]["accepted"], 0)
        for fixture in contract["fixtures"]:
            self.assertEqual(fixture["acceptance"], "OPEN")
            for key in ("reference_capture", "target_capture", "geometry", "interaction_trace", "measurement"):
                self.assertIsNone(fixture[key])

    def test_appkit_contracts(self):
        c = load("23_DESIGN_TOKENS/g27-19-window-chrome-contracts.json")
        api = {x["id"]: x for x in c["api"]}
        self.assertEqual(api["toolbar-style"]["default"], "automatic")
        self.assertEqual(set(api["toolbar-style"]["values"]), {"automatic","unified","expanded","preference","unifiedCompact"})
        self.assertEqual(api["titlebar-separator"]["default"], "automatic")
        self.assertTrue(api["splitview-fullheight"]["default"])
        self.assertEqual(set(api["scroll-edge"]["values"]), {"automatic","hard","soft"})
        self.assertEqual(api["titlebar-direction"]["values"], ["leftToRight","rightToLeft"])
        self.assertIsNone(c["window_radius"]["radius_points"])
        self.assertIsNone(c["window_radius"]["radius_pixels"])
        self.assertTrue(c["toolbar_hig"]["system_overflow"])
        self.assertFalse(c["toolbar_hig"]["manual_overflow_menu"])
        self.assertEqual(c["sidebar_hig"]["sizes"], ["small","medium","large"])
        self.assertTrue(c["sidebar_hig"]["edge_to_edge"])
        self.assertTrue(c["macos27_changes"]["facts"])

    def test_evidence_graph_and_component_documents(self):
        registry = load("SOURCES.json")
        source_ids = {x["id"] for x in registry["sources"]}
        source_dir = {x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        claims = {x["id"]: x for x in registry["claims"]}
        typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        catalog = {x["id"]: x["record"] for x in rows("28_COVERAGE_MATRIX/components.csv")}
        relations = {(x["source_component"],x["target_claim"],x["target_family"]) for x in rows("28_COVERAGE_MATRIX/relations.csv")}
        g27 = [x for x in typed["claims"] if x["id"].startswith("g27-19.")]
        self.assertEqual(len(g27), 15)
        for claim in g27:
            self.assertIn(claim["id"], claims)
            self.assertTrue(set(claims[claim["id"]]["sources"]).issubset(source_ids))
            self.assertIn(claim["source_id"], source_dir)
            for component in claim["components"]:
                self.assertIn(component, catalog)
                self.assertIn((component,claim["id"],"g27-19"),relations)
                self.assertIn(claim["id"],(ROOT/catalog[component]).read_text(encoding="utf-8"))
        self.assertEqual(len(registry["sources"]),len(source_ids))
        self.assertEqual(len(registry["claims"]),len(claims))
        self.assertEqual(len(source_dir),load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")["stats"]["sources"])
        self.assertEqual(len(catalog),len(typed["components"]))
        self.assertEqual(len(relations),len(rows("28_COVERAGE_MATRIX/relations.csv")))

    def test_window_chrome_source_links(self):
        doc=(ROOT/"G27_19_WINDOW_GLASS_CHROME.md").read_text(encoding="utf-8")
        for link in (
            "https://developer.apple.com/videos/play/wwdc2026/102/",
            "https://developer.apple.com/design/human-interface-guidelines/toolbars",
            "https://developer.apple.com/design/human-interface-guidelines/sidebars",
            "https://developer.apple.com/design/human-interface-guidelines/scroll-views",
            "https://developer.apple.com/documentation/appkit/nswindow",
            "https://developer.apple.com/documentation/appkit/nsbackgroundextensionview",
        ):
            self.assertIn(link,doc)
        self.assertIn("under 15 characters",doc)
        self.assertIn("44 fixtures",doc)

if __name__ == "__main__":
    unittest.main()
