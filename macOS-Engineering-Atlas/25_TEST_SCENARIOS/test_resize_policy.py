import csv
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "atlas_resize_policy", ROOT / "26_INTERACTIVE_EXAMPLES/resize_policy.py"
)
model = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = model
SPEC.loader.exec_module(model)
P = model.Policy


class ResizePolicyContracts(unittest.TestCase):
    def test_last_frame_policy_replaces_previous(self):
        p = model.ResizePolicy()
        p.set_frame(P.FRAME_RATIO)
        self.assertEqual(p.effective(interactive=True), P.FRAME_RATIO)
        p.set_frame(P.FRAME_INCREMENTS)
        self.assertEqual(p.effective(interactive=True), P.FRAME_INCREMENTS)
        p.set_frame(P.FRAME_RATIO)
        self.assertEqual(p.effective(interactive=True), P.FRAME_RATIO)

    def test_content_precedes_matching_frame_policy(self):
        p = model.ResizePolicy(P.FRAME_RATIO, content_ratio=True)
        self.assertEqual(p.effective(interactive=True), P.CONTENT_RATIO)
        p = model.ResizePolicy(P.FRAME_INCREMENTS, content_increments=True)
        self.assertEqual(p.effective(interactive=True), P.CONTENT_INCREMENTS)

    def test_unknown_cross_family_not_guessed(self):
        for p in (model.ResizePolicy(P.FRAME_RATIO, content_increments=True),
                  model.ResizePolicy(P.FRAME_INCREMENTS, content_ratio=True),
                  model.ResizePolicy(content_ratio=True, content_increments=True)):
            self.assertEqual(p.effective(interactive=True), P.UNKNOWN)

    def test_programmatic_bypasses_only_ratio_increment_policy(self):
        for frame in (P.NONE, P.FRAME_RATIO, P.FRAME_INCREMENTS):
            for ratio in (False, True):
                for increments in (False, True):
                    p = model.ResizePolicy(frame, ratio, increments)
                    self.assertEqual(p.effective(interactive=False), P.NONE)

    def test_delegate_accept_override_and_decline(self):
        old, proposed = (640, 480), (800, 600)
        self.assertEqual(model.delegate_decision(old, proposed), proposed)
        self.assertEqual(model.delegate_decision(old, proposed, lambda a, b: a), old)
        self.assertEqual(model.delegate_decision(old, proposed, lambda a, b: (700, 500)),
                         (700, 500))

    def test_evidence_registered_and_linked(self):
        data = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        sources = {s["id"] for s in data["sources"]}
        claims = {c["id"]: c for c in data["claims"] if c["id"].startswith("windows.l06-")}
        self.assertGreaterEqual(len(claims), 8)
        with (ROOT / "28_COVERAGE_MATRIX/relations.csv").open(encoding="utf-8") as f:
            relations = {(r["source_component"], r["target_claim"]) for r in csv.DictReader(f)}
        for cid, claim in claims.items():
            self.assertEqual(claim["status"], "VERIFIED_OFFICIAL")
            self.assertLessEqual(set(claim["sources"]), sources)
            self.assertIn(("window.resize", cid), relations)
