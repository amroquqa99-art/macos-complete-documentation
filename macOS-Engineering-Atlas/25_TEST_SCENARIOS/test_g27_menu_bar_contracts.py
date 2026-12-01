"""G27-20 menu bar and app-menu contract integrity."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def rows(path):
    with (ROOT/path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

class MenuBarContracts(unittest.TestCase):
    def test_fixtures_remain_open(self):
        c = load("23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json")
        self.assertEqual(len(c["fixtures"]),44)
        self.assertEqual(c["stats"]["fixtures"],44)
        self.assertEqual(c["stats"]["executed_reference"],0)
        self.assertEqual(c["stats"]["executed_target"],0)
        self.assertEqual(c["stats"]["accepted"],0)
        for fixture in c["fixtures"]:
            self.assertEqual(fixture["acceptance"],"OPEN")
            for key in ("reference_capture","target_capture","geometry","interaction_trace","measurement"):
                self.assertIsNone(fixture[key])

    def test_menu_semantics(self):
        c = load("23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json")
        self.assertEqual(c["menu_item"]["image_visibility_default"],"automatic")
        self.assertEqual(set(c["menu_item"]["image_visibility_values"]),{"automatic","hidden","visible"})
        self.assertTrue(c["menu_structure"]["window_menu_even_single_window"])
        self.assertTrue(c["menu_structure"]["dynamic_alternates"]["hidden_by_default"])
        self.assertTrue(c["status_item"]["isVisible_default"])
        self.assertEqual(c["status_item"]["width_modes"],["fixed","squareLength","variableLength"])
        self.assertEqual(c["menu_bar_extra"]["styles"],["automatic","menu","window"])
        self.assertEqual(c["menu_bar_extra"]["default"],"automatic")
        self.assertIn("hideMenuBar requires hideDock",c["presentation_options"]["dependencies"])

    def test_sources_relations_and_component_docs(self):
        registry = load("SOURCES.json")
        source_ids = {x["id"] for x in registry["sources"]}
        source_dir = {x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        claims = {x["id"]:x for x in registry["claims"]}
        typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        catalog = {x["id"]:x["record"] for x in rows("28_COVERAGE_MATRIX/components.csv")}
        relations = {(x["source_component"],x["target_claim"],x["target_family"]) for x in rows("28_COVERAGE_MATRIX/relations.csv")}
        g27 = [x for x in typed["claims"] if x["id"].startswith("g27-20.")]
        self.assertEqual(len(g27),13)
        for claim in g27:
            self.assertIn(claim["id"],claims)
            self.assertTrue(set(claims[claim["id"]]["sources"]).issubset(source_ids))
            self.assertIn(claim["source_id"],source_dir)
            for component in claim["components"]:
                self.assertIn(component,catalog)
                self.assertIn((component,claim["id"],"g27-20"),relations)
                self.assertIn(claim["id"],(ROOT/catalog[component]).read_text(encoding="utf-8"))
        self.assertEqual(len(registry["sources"]),len(source_ids))
        self.assertEqual(len(registry["claims"]),len(claims))
        self.assertEqual(len(source_dir),load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")["stats"]["sources"])
        self.assertEqual(len(catalog),len(typed["components"]))
        self.assertEqual(len(relations),len(rows("28_COVERAGE_MATRIX/relations.csv")))

    def test_image_reference_and_docs(self):
        c = load("23_DESIGN_TOKENS/g27-20-menu-bar-contracts.json")
        self.assertEqual(c["visual_reference"]["id"],"menus")
        self.assertTrue(c["visual_reference"]["url"].startswith("https://"))
        doc=(ROOT/"G27_20_MENU_BAR_MENUS.md").read_text(encoding="utf-8")
        self.assertIn(c["visual_reference"]["url"],doc)
        self.assertIn("44 fixtures",doc)
        self.assertIn("automatic",doc)

if __name__ == "__main__":
    unittest.main()
