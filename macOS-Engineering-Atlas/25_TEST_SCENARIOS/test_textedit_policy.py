"""Independent TextEdit-inspired conversion policy, not a macOS implementation."""
import unittest


def encode_plain(text, encoding, *, rich_features=False, loss_confirmed=False):
    if rich_features and loss_confirmed is not True:
        raise ValueError("confirm removal of rich features")
    return text.encode(encoding, errors="strict")


def smart_punctuation_allowed(mode, enabled, rich_only):
    if mode not in ("plain", "rich", "html_formatted", "html_source"):
        raise ValueError("unknown document mode")
    return enabled is True and mode != "html_source" and (
        not rich_only or mode == "rich"
    )


class TextEditPolicy(unittest.TestCase):
    def test_utf8_roundtrip(self):
        text = "العربية café e\u0301 🧪"
        self.assertEqual(encode_plain(text, "utf-8").decode("utf-8"), text)

    def test_legacy_encoding_rejects_loss(self):
        with self.assertRaises(UnicodeEncodeError):
            encode_plain("العربية", "ascii")

    def test_format_loss_requires_confirmation(self):
        with self.assertRaises(ValueError):
            encode_plain("text", "utf-8", rich_features=True)
        self.assertEqual(encode_plain("text", "utf-8", rich_features=True,
                                      loss_confirmed=True), b"text")

    def test_confirmation_does_not_allow_encoding_loss(self):
        with self.assertRaises(UnicodeEncodeError):
            encode_plain("🧪", "ascii", rich_features=True, loss_confirmed=True)

    def test_source_mode_protection(self):
        self.assertFalse(smart_punctuation_allowed("html_source", True, False))
        self.assertTrue(smart_punctuation_allowed("html_formatted", True, False))

    def test_rich_only_and_disabled(self):
        self.assertTrue(smart_punctuation_allowed("rich", True, True))
        self.assertFalse(smart_punctuation_allowed("plain", True, True))
        self.assertFalse(smart_punctuation_allowed("rich", False, False))

    def test_unknown_mode(self):
        with self.assertRaises(ValueError):
            smart_punctuation_allowed("unknown", True, False)


if __name__ == "__main__":
    unittest.main()
