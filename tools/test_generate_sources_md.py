"""اختبارات مولّد وثيقة المصادر."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_sources_md as gsm  # noqa: E402

SAMPLE = {
    "file": "history/system-7-6-1.png",
    "version_label": "System 7.6.1",
    "source_url": "https://upload.wikimedia.org/wikipedia/en/a/ab/X.png",
    "source_page": "https://en.wikipedia.org/wiki/File:X.png",
    "sha1": "0123456789abcdef0123",
    "sha256": "0123456789abcdef0123456789abcdef",
    "width": 640, "height": 480, "bytes": 466932,
    "license": "Fair use",
    "verification": "SHA-1 matches Wikimedia imageinfo API",
    "verified_on": "2026-11-28",
}


class TestFormatBytes(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(gsm.format_bytes(0), "—")

    def test_small(self):
        self.assertIn("B", gsm.format_bytes(512))

    def test_kilobytes(self):
        out = gsm.format_bytes(466932)
        self.assertIn("KB", out)
        self.assertIn("456", out)

    def test_megabytes(self):
        out = gsm.format_bytes(5_000_000)
        self.assertIn("MB", out)


class TestGroupAssets(unittest.TestCase):
    def test_order_is_history_current_features_videos(self):
        assets = [
            {"file": "videos/a.jpg"},
            {"file": "features/b.jpg"},
            {"file": "current/c.jpg"},
            {"file": "history/d.png"},
        ]
        groups = gsm.group_assets(assets)
        self.assertEqual(list(groups.keys()), ["history", "current", "features", "videos"])

    def test_unknown_groups_come_last_alphabetically(self):
        assets = [{"file": "zz/a.jpg"}, {"file": "aa/b.jpg"}, {"file": "history/c.png"}]
        groups = gsm.group_assets(assets)
        self.assertEqual(list(groups.keys()), ["history", "aa", "zz"])


class TestMergeFragments(unittest.TestCase):
    def test_merge_dedupes_by_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "a.json").write_text(json.dumps({"assets": [SAMPLE]}), encoding="utf-8")
            (p / "b.json").write_text(
                json.dumps({"assets": [{**SAMPLE, "bytes": 999}]}), encoding="utf-8"
            )
            merged = gsm.merge_fragments(p)
            self.assertEqual(len(merged["assets"]), 1)
            self.assertEqual(merged["assets"][0]["bytes"], 999)


class TestAssetRow(unittest.TestCase):
    def test_row_contains_path_and_digest_prefix(self):
        row = gsm.asset_row(SAMPLE, 7)
        self.assertIn("`history/system-7-6-1.png`", row)
        self.assertIn("0123456789ab", row)
        self.assertNotIn("\n", row)
        self.assertTrue(row.startswith("| 7 |"))

    def test_row_uses_source_page_link(self):
        row = gsm.asset_row(SAMPLE, 1)
        self.assertIn("https://en.wikipedia.org/wiki/File:X.png", row)

    def test_pipe_in_text_is_escaped(self):
        row = gsm.asset_row({**SAMPLE, "version_label": "A | B"}, 1)
        self.assertIn("A \\| B", row)


class TestRenderDocument(unittest.TestCase):
    def test_contains_headings_and_evidence_terms(self):
        doc = gsm.render_document([SAMPLE], "2026-11-28")
        self.assertIn("# مصادر الوسائط والتحقق منها", doc)
        self.assertIn("SHA-1", doc)
        self.assertIn("imageinfo", doc)
        self.assertIn("Fair use", doc)
        self.assertIn("2026-11-28", doc)

    def test_mac_os_9_caveat_appears_when_history_present(self):
        assets = [SAMPLE, {"file": "history/mac-os-9-0-4.png", "license": "Fair use",
                           "verification": "x", "verified_on": "2026-11-28"}]
        doc = gsm.render_document(assets, "2026-11-28")
        self.assertIn("9.2.2", doc)
        self.assertIn("9.0.4", doc)

    def test_table_header_and_separator_present(self):
        doc = gsm.render_document([SAMPLE], "2026-11-28")
        self.assertIn("| # | الملف المحلي | ما تُظهره |", doc)
        self.assertIn("|---|---|---|---|---|---|---|---|---|---|", doc)

    def test_summary_counts_assets(self):
        doc = gsm.render_document([SAMPLE, {**SAMPLE, "file": "current/x.jpg"}], "2026-11-28")
        self.assertIn("**2**", doc)


class TestLoadManifest(unittest.TestCase):
    def test_load_reads_json(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "SOURCES.json"
            p.write_text(json.dumps({"assets": [SAMPLE]}), encoding="utf-8")
            self.assertEqual(len(gsm.load_manifest(p)["assets"]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
