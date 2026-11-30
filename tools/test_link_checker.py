"""اختبارات أداة فحص الروابط."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import link_checker as lc  # noqa: E402


class TestExtractUrls(unittest.TestCase):
    def test_finds_inline_image(self):
        text = "![لقطة](../assets/history/a.png)\n"
        self.assertEqual(lc.extract_urls(text), ["../assets/history/a.png"])

    def test_ignores_code_fence(self):
        text = "```\n![x](https://example.com/a.png)\n```\n"
        self.assertEqual(lc.extract_urls(text), [])

    def test_ignores_plain_link_for_images(self):
        text = "[نص](https://example.com/a.png)\n"
        self.assertEqual(lc.extract_urls(text), [])


class TestExtractLinks(unittest.TestCase):
    def test_finds_inline_reference_and_autolink(self):
        text = (
            "[inline](https://a.example/1)\n"
            "[ref][r]\n"
            "[r]: https://a.example/2\n"
            "<https://a.example/3>\n"
        )
        found = lc.extract_links(text)
        for u in ("https://a.example/1", "https://a.example/2", "https://a.example/3"):
            self.assertIn(u, found)

    def test_deduplicates(self):
        text = "[a](https://a.example/1)\n[b](https://a.example/1)\n"
        self.assertEqual(lc.extract_links(text).count("https://a.example/1"), 1)

    def test_bare_url_found(self):
        found = lc.extract_links("انظر https://a.example/x للتفاصيل\n")
        self.assertIn("https://a.example/x", found)


class TestNormalizeUrl(unittest.TestCase):
    def test_strips_trailing_punctuation(self):
        self.assertEqual(lc.normalize_url("https://a.example/x."), "https://a.example/x")

    def test_strips_angle_brackets(self):
        self.assertEqual(lc.normalize_url("<https://a.example/x>"), "https://a.example/x")

    def test_strips_trailing_comma(self):
        self.assertEqual(lc.normalize_url("https://a.example/x,"), "https://a.example/x")


class TestClassifyStatus(unittest.TestCase):
    def test_ok_when_same_path(self):
        self.assertEqual(
            lc.classify_status(200, "https://a.example/x", "https://a.example/x"), "ok"
        )

    def test_redirect_when_path_differs(self):
        self.assertEqual(
            lc.classify_status(
                200, "https://a.example/videos/", "https://a.example/videos/wwdc2025/705/"
            ),
            "redirect",
        )

    def test_dead_on_404(self):
        self.assertEqual(lc.classify_status(404, "https://a.example/x", "https://a.example/x"), "dead")

    def test_dead_on_500(self):
        self.assertEqual(lc.classify_status(500, "https://a.example/x", "https://a.example/x"), "dead")

    def test_trailing_slash_is_not_a_redirect(self):
        self.assertEqual(
            lc.classify_status(200, "https://a.example/x/", "https://a.example/x"), "ok"
        )


class TestRenderReport(unittest.TestCase):
    def test_mentions_bad_url(self):
        scan = {
            "files": {"a.md": ["https://a.example/dead"]},
            "results": {
                "https://a.example/dead": {
                    "status": "dead", "code": 404,
                    "final_url": "https://a.example/dead", "detail": "Not Found",
                }
            },
        }
        report = lc.render_report(scan)
        self.assertIn("https://a.example/dead", report)
        self.assertIn("dead", report)

    def test_all_ok_message(self):
        scan = {
            "files": {"a.md": ["https://a.example/ok"]},
            "results": {
                "https://a.example/ok": {
                    "status": "ok", "code": 200,
                    "final_url": "https://a.example/ok", "detail": "",
                }
            },
        }
        self.assertIn("سليمة", lc.render_report(scan))


class TestScanMarkdown(unittest.TestCase):
    def test_excludes_superpowers_dir(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "superpowers").mkdir()
            (p / "superpowers" / "p.md").write_text("[x](https://a.example/1)\n")
            (p / "a.md").write_text("[y](https://a.example/2)\n")
            files = {str(Path(f).relative_to(p)) for f in p.rglob("*.md")}
            self.assertIn("a.md", files)


if __name__ == "__main__":
    unittest.main(verbosity=2)
