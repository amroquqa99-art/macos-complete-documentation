import importlib.util
import itertools
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("atlas_material", ROOT / "26_INTERACTIVE_EXAMPLES/material_policy.py")
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)


class MaterialPolicyContracts(unittest.TestCase):
    def test_roles(self):
        for role, expected in (("content", "standard"), ("navigation", "regular"), ("media-control", "clear")):
            self.assertEqual(model.choose(model.MaterialRequest(role, "within-window"))["material"], expected)

    def test_backdrop_permission(self):
        for available in (False, True):
            result = model.choose(model.MaterialRequest("navigation", "behind-window", external_sampling=available))
            self.assertEqual(result["material"], "regular" if available else "opaque-fallback")

    def test_conditional_dimming(self):
        for bright, existing in itertools.product((False, True), repeat=2):
            result = model.choose(model.MaterialRequest("media-control", "within-window", bright_media=bright, existing_dimming=existing))
            self.assertEqual(result["author_dimming"], 0.35 if bright and not existing else None)

    def test_accessibility_flags_independent(self):
        for transparency, contrast, motion in itertools.product((False, True), repeat=3):
            result = model.choose(model.MaterialRequest("navigation", "within-window", reduce_transparency=transparency, increase_contrast=contrast, reduce_motion=motion))
            self.assertEqual(result["material"], "opaque-fallback" if transparency else "regular")
            self.assertEqual(result["emphasize_boundary"], contrast)
            self.assertEqual(result["elastic_motion"], not transparency and not motion)

    def test_dimming_never_applied_to_fallback(self):
        result = model.choose(model.MaterialRequest("media-control", "behind-window", bright_media=True))
        self.assertIsNone(result["author_dimming"])

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            model.choose(model.MaterialRequest("invalid", "within-window"))
        with self.assertRaises(ValueError):
            model.choose(model.MaterialRequest("navigation", "invalid"))

    def test_reference_tokens_not_promoted(self):
        data = json.loads((ROOT / "23_DESIGN_TOKENS/visual.json").read_text(encoding="utf-8"))
        self.assertFalse(data["reference_observed"])
        self.assertTrue(all(t["value"] is None and t["status"] == "UNKNOWN" for t in data["reference_tokens"]))
        token = next(t for t in data["design_guidance_tokens"] if t["id"] == "glass.clear.author-dimming.bright-media")
        self.assertEqual(token["value"], 0.35)
        registry = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))
        self.assertIn(token["claim"], {c["id"] for c in registry["claims"]})
