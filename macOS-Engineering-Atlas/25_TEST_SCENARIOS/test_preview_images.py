"""Independent image geometry and export policy; not Apple runtime behavior."""
from fractions import Fraction
import unittest


def fit_dimensions(width, height, box_width, box_height):
    """Candidate: floor to fit, minimum one pixel per axis."""
    values = (width, height, box_width, box_height)
    if any(type(x) is not int or x <= 0 for x in values):
        raise ValueError("positive integer dimensions required")
    scale = min(Fraction(box_width, width), Fraction(box_height, height))
    return max(1, int(width * scale)), max(1, int(height * scale))


def may_export(*, encoder_available, source_distinct, has_alpha,
               encoder_alpha, flatten_confirmed=False):
    """Do not infer codec availability from a file extension."""
    return (
        encoder_available is True and source_distinct is True
        and (has_alpha is False or encoder_alpha is True or flatten_confirmed is True)
    )


class ImagePolicy(unittest.TestCase):
    def test_landscape_portrait(self):
        self.assertEqual(fit_dimensions(400, 200, 150, 150), (150, 75))
        self.assertEqual(fit_dimensions(200, 400, 150, 150), (75, 150))

    def test_extreme_aspect_ratio(self):
        self.assertEqual(fit_dimensions(10000, 1, 1, 1), (1, 1))

    def test_invalid_dimensions(self):
        for width in (0, -1, 1.2, True):
            with self.subTest(width=width), self.assertRaises(ValueError):
                fit_dimensions(width, 100, 100, 100)

    def test_fit_never_exceeds_bounds(self):
        for w in range(1, 20):
            for h in range(1, 20):
                x, y = fit_dimensions(w, h, 7, 11)
                self.assertTrue(1 <= x <= 7 and 1 <= y <= 11)

    def test_alpha_loss_requires_consent(self):
        args = dict(encoder_available=True, source_distinct=True,
                    has_alpha=True, encoder_alpha=False)
        self.assertFalse(may_export(**args))
        self.assertTrue(may_export(**args, flatten_confirmed=True))
        self.assertTrue(may_export(**(args | {"encoder_alpha": True})))

    def test_no_overwrite_or_missing_encoder(self):
        args = dict(encoder_available=True, source_distinct=True,
                    has_alpha=False, encoder_alpha=False)
        self.assertTrue(may_export(**args))
        for key in ("encoder_available", "source_distinct"):
            self.assertFalse(may_export(**(args | {key: False})))


if __name__ == "__main__":
    unittest.main()
