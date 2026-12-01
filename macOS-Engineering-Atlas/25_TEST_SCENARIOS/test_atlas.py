import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class AtlasContracts(unittest.TestCase):
    def test_derived_relations_match_record_evidence(self):
        claims = json.loads((ROOT / "SOURCES.json").read_text())
        known_claims = {claim["id"] for claim in claims["claims"]}
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        derived = []
        for row in rows:
            if not row["record"]:
                continue
            text = (ROOT / row["record"]).read_text(encoding="utf-8")
            # Accept both record shapes: the short form with an evidence section
            # and the 32-field table whose evidence row carries the claim IDs.
            cited = set(re.findall(r"`([a-z][\w-]*\.[\w.-]+)`", text))
            refs = cited & known_claims
            self.assertTrue(
                refs,
                (row["record"], "no registered evidence claim cited"),
            )
            for ref in sorted(refs):
                derived.append([row["id"], ref, ref.split(".", 1)[0]])
        with (ROOT / "28_COVERAGE_MATRIX/relations.csv").open() as stream:
            stored = list(csv.reader(stream))
        self.assertEqual(stored[0], ["source_component", "target_claim", "target_family"])
        self.assertEqual(stored[1:], sorted(derived, key=lambda e: (e[0], e[1])))
        self.assertEqual(len({tuple(r) for r in stored[1:]}), len(stored) - 1)

    def test_baseline_is_stable_and_beta_is_separate(self):
        data = json.loads((ROOT / "reference.json").read_text())
        self.assertEqual(data["stable"]["build"], "26B131")
        self.assertNotEqual(data["stable"]["build"], data["beta"]["build"])

    def test_catalog_links_and_ids(self):
        with (ROOT / "28_COVERAGE_MATRIX/components.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        ids = {row["id"] for row in rows}
        self.assertEqual(len(ids), len(rows))
        self.assertGreater(len(ids), 100)
        for row in rows:
            with self.subTest(row=row["id"]):
                self.assertIn(row["state"], {"discovered", "specified"})
                if row["state"] == "specified":
                    self.assertTrue((ROOT / row["record"]).is_file())
                else:
                    self.assertEqual(row["record"], "")

    def test_tokens_do_not_invent_unknown_values(self):
        data = json.loads((ROOT / "23_DESIGN_TOKENS/dock.json").read_text())
        for token in data["reference_tokens"]:
            with self.subTest(token=token["id"]):
                self.assertEqual(token["status"], "UNKNOWN")
                self.assertIsNone(token["value"])

    def test_dock_scenarios_follow_model(self):
        model = json.loads((ROOT / "24_STATE_MACHINES/dock.json").read_text())
        scenarios = json.loads((ROOT / "25_TEST_SCENARIOS/dock.json").read_text())
        transitions = {}
        for row in model["transitions"]:
            key = (row["from"], row["event"])
            self.assertNotIn(key, transitions)
            self.assertIn(row["from"], model["states"])
            self.assertIn(row["to"], model["states"])
            transitions[key] = row["to"]
        covered = set()
        for case in scenarios:
            with self.subTest(case=case["id"]):
                state = model["initial"]
                for event in case["events"]:
                    key = state, event
                    covered.add(key)
                    state = transitions[key]
                self.assertEqual(state, case["expected"])
        self.assertEqual(covered, set(transitions))

    def test_component_claims_reference_known_sources(self):
        data = json.loads((ROOT / "SOURCES.json").read_text())
        ids = {source["id"] for source in data["sources"]}
        self.assertEqual(len(ids), len(data["sources"]))
        for claim in data["claims"]:
            with self.subTest(claim=claim["id"]):
                self.assertTrue(claim["sources"])
                self.assertLessEqual(set(claim["sources"]), ids)
                self.assertIn(
                    claim["status"],
                    {"VERIFIED_OFFICIAL", "VERIFIED_SOURCE_CODE", "SUPPORTED_SECONDARY", "ANALYSIS"},
                )
                self.assertTrue(claim["locator"])

    def test_split_view_detach_leaves_other_window_full_screen(self):
        path = ROOT / "24_STATE_MACHINES/split-view.json"
        self.assertTrue(path.is_file(), "Split View outcome model is missing")
        model = json.loads(path.read_text(encoding="utf-8"))
        self.assertTrue(model["states"])
        self.assertEqual(model["status"], "INFERRED")
        claims = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))["claims"]
        claim_ids = {claim["id"] for claim in claims}
        transitions = {}
        for row in model["transitions"]:
            key = row["from"], row["event"]
            self.assertNotIn(key, transitions)
            self.assertIn(row["from"], model["states"])
            self.assertIn(row["to"], model["states"])
            self.assertIn(row["claim"], claim_ids)
            transitions[key] = row["to"]
        for moved, remaining in (("a", "b"), ("b", "a")):
            with self.subTest(moved=moved):
                state = transitions["pair-in-split-space", f"move-{moved}-to-desktop"]
                self.assertEqual(
                    model["states"][state],
                    {moved: "desktop", remaining: "full-screen-own-space"},
                )
