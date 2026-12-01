"""G27-21 system overlay, Dock, notifications and Spotlight integrity."""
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

class SystemOverlayContracts(unittest.TestCase):
    def test_fixtures_open_and_unexecuted(self):
        c = load("23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json")
        self.assertEqual(len(c["fixtures"]),67)
        self.assertEqual(c["stats"]["fixtures"],67)
        self.assertEqual(c["stats"]["executed_reference"],0)
        self.assertEqual(c["stats"]["executed_target"],0)
        self.assertEqual(c["stats"]["accepted"],0)
        for fixture in c["fixtures"]:
            self.assertEqual(fixture["acceptance"],"OPEN")
            for key in ("reference_capture","target_capture","geometry","interaction_trace","measurement"):
                self.assertIsNone(fixture[key])

    def test_dock_control_center_notifications_spotlight(self):
        f=load("23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json")["facts"]
        self.assertEqual(f["dock"]["positions"],["left","bottom","right"])
        self.assertEqual(f["dock_tile"]["app_tile_default"],"applicationIconImage")
        self.assertFalse(f["dock_tile"]["app_tile_small_icon_badge"])
        self.assertEqual(f["control_center"]["privacy_indicators"]["microphone"],"orange dot")
        self.assertEqual(f["control_center"]["privacy_indicators"]["camera"],"green dot")
        self.assertEqual(f["control_center"]["privacy_indicators"]["system_audio_recording"],"purple dot")
        self.assertEqual(f["control_center"]["privacy_indicators"]["location"],"arrow")
        self.assertEqual(f["notifications"]["preview_modes"],["Always","When Unlocked","Never"])
        self.assertEqual(f["notifications"]["interruption_levels"]["critical"].split(";")[0],"approved entitlement")
        self.assertIn("alert",f["notifications"]["deprecated_option"])
        self.assertEqual(f["spotlight"]["browse_modes"],["Applications","Files","Actions","Clipboard"])
        self.assertIn("private on-device",f["spotlight"]["index_privacy"])

    def test_apple_intelligence_language_and_version_gates(self):
        f=load("23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json")["facts"]
        self.assertEqual(len(f["apple_intelligence"]["supported_languages"]),16)
        self.assertFalse(f["apple_intelligence"]["arabic_supported"])
        self.assertEqual(len(f["siri_ai"]["supported_languages"]),6)
        self.assertEqual(f["siri_ai"]["unsupported_language_example"],"Arabic")
        self.assertTrue(any("M1 or later" in x for x in f["siri_ai"]["hardware"]))
        self.assertEqual(f["future"]["live_activities_mac"],"macOS 27.3 or later only; outside inherited 27.2.1 baseline")

    def test_sources_relations_and_component_docs(self):
        registry=load("SOURCES.json")
        source_ids={x["id"] for x in registry["sources"]}
        source_dir={x["id"] for x in load("21_EVIDENCE_LIBRARY/g27-source-directory.json")["sources"]}
        claim_map={x["id"]:x for x in registry["claims"]}
        typed=load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        catalog={x["id"]:x["record"] for x in rows("28_COVERAGE_MATRIX/components.csv")}
        relation_rows=rows("28_COVERAGE_MATRIX/relations.csv")
        relations={(x["source_component"],x["target_claim"],x["target_family"]) for x in relation_rows}
        new=[x for x in typed["claims"] if x["id"].startswith("g27-21.")]
        self.assertEqual(len(new),23)
        for claim in new:
            self.assertIn(claim["id"],claim_map)
            self.assertTrue(set(claim_map[claim["id"]]["sources"]).issubset(source_ids))
            self.assertIn(claim["source_id"],source_dir)
            for component in claim["components"]:
                self.assertIn(component,catalog)
                self.assertIn((component,claim["id"],"g27-21"),relations)
                self.assertIn(claim["id"],(ROOT/catalog[component]).read_text(encoding="utf-8"))
        self.assertEqual(len(registry["sources"]),len(source_ids))
        self.assertEqual(len(registry["claims"]),len(claim_map))
        self.assertEqual(len(source_dir),load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")["stats"]["sources"])
        self.assertEqual(len(catalog),len(typed["components"]))
        self.assertEqual(len(relations),len(relation_rows))

    def test_visual_reference_links(self):
        c=load("23_DESIGN_TOKENS/g27-21-system-overlays-contracts.json")
        self.assertEqual({x["id"] for x in c["visual_references"]},{"dock-background","spotlight-results","ask-siri"})
        for x in c["visual_references"]:
            self.assertTrue(x["url"].startswith("https://"))
            self.assertFalse(x["calibrated"])
        doc=(ROOT/"G27_21_DOCK_OVERLAYS_SPOTLIGHT.md").read_text(encoding="utf-8")
        for x in c["visual_references"]:
            self.assertIn(x["url"],doc)
        self.assertIn("Arabic is absent",doc)
        self.assertIn("27.3 or later",doc)

if __name__ == "__main__":
    unittest.main()
