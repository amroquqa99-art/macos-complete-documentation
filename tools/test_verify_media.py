"""اختبارات أداة التحقق من وسائط التوثيق."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify_media as vm  # noqa: E402

PNG_BYTES = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\nIDATx\x9cc\x00\x01"
    b"\x00\x00\x05\x00\x01\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
)


class TestHashes(unittest.TestCase):
    def test_sha256_of_known_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.bin"
            p.write_bytes(b"hello")
            self.assertEqual(
                vm.sha256_file(p),
                "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
            )

    def test_sha1_of_known_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.bin"
            p.write_bytes(b"hello")
            self.assertEqual(
                vm.sha1_file(p),
                "aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d",
            )


class TestImageDimensions(unittest.TestCase):
    def test_image_dimensions_returns_none_for_non_image(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.txt"
            p.write_text("not an image")
            self.assertIsNone(vm.image_dimensions(p))

    def test_image_dimensions_reads_real_png(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.png"
            p.write_bytes(PNG_BYTES)
            dims = vm.image_dimensions(p)
            self.assertIsNotNone(dims, "identify must decode a valid PNG")
            self.assertEqual(dims, (1, 1))


class TestManifest(unittest.TestCase):
    def test_manifest_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            m = {"assets": [{"file": "history/x.png", "sha256": "deadbeef"}]}
            errs = vm.check_manifest_files(m, Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("history/x.png", errs[0])

    def test_manifest_checksum_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "history").mkdir()
            (Path(d) / "history" / "x.png").write_bytes(b"hello")
            m = {"assets": [{"file": "history/x.png", "sha256": "0" * 64}]}
            errs = vm.check_manifest_files(m, Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("sha256", errs[0])

    def test_manifest_sha1_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "x.png").write_bytes(b"hello")
            m = {"assets": [{"file": "x.png", "sha1": "0" * 40}]}
            errs = vm.check_manifest_files(m, Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("sha1", errs[0])

    def test_manifest_dimension_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "x.png").write_bytes(PNG_BYTES)
            m = {"assets": [{"file": "x.png", "width": 999, "height": 999}]}
            errs = vm.check_manifest_files(m, Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("dimension", errs[0])

    def test_manifest_correct_entry_passes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.png"
            p.write_bytes(PNG_BYTES)
            m = {"assets": [{
                "file": "x.png",
                "sha256": vm.sha256_file(p),
                "width": 1, "height": 1,
            }]}
            self.assertEqual(vm.check_manifest_files(m, Path(d)), [])


class TestMarkdownRefs(unittest.TestCase):
    def test_relative_ref_to_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "sub").mkdir()
            (Path(d) / "sub" / "a.md").write_text("![x](../assets/missing.png)\n")
            errs = vm.check_markdown_refs(Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("missing.png", errs[0])

    def test_relative_ref_to_existing_file_passes(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "assets").mkdir()
            (Path(d) / "assets" / "ok.png").write_bytes(PNG_BYTES)
            (Path(d) / "a.md").write_text("![x](assets/ok.png)\n")
            self.assertEqual(vm.check_markdown_refs(Path(d)), [])

    def test_anchor_suffix_is_stripped(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "assets").mkdir()
            (Path(d) / "assets" / "ok.png").write_bytes(PNG_BYTES)
            (Path(d) / "a.md").write_text("![x](assets/ok.png#frag)\n")
            self.assertEqual(vm.check_markdown_refs(Path(d)), [])

    def test_external_image_ref_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("![x](https://example.com/a.png)\n")
            errs = vm.check_external_image_refs(Path(d))
            self.assertEqual(len(errs), 1)
            self.assertIn("https://example.com/a.png", errs[0])

    def test_external_refs_are_not_missing_refs(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "a.md").write_text("![x](https://example.com/a.png)\n")
            self.assertEqual(vm.check_markdown_refs(Path(d)), [])

    def test_superpowers_dir_is_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "superpowers" / "plans").mkdir(parents=True)
            (Path(d) / "superpowers" / "plans" / "p.md").write_text(
                "![x](https://example.com/a.png)\n"
            )
            self.assertEqual(vm.check_external_image_refs(Path(d)), [])


class TestManifestFile(unittest.TestCase):
    def test_load_manifest_reads_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "SOURCES.json"
            p.write_text(json.dumps({"assets": [{"file": "x.png"}]}), encoding="utf-8")
            m = vm.load_manifest(p)
            self.assertEqual(len(m["assets"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
