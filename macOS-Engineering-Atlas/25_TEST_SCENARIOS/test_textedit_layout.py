"""Independent layout policy; no claim of Apple rendering parity."""
import unittest
from dataclasses import dataclass, replace
from math import isfinite


@dataclass(frozen=True)
class Paragraph:
    text: str
    direction: str = "natural"
    orientation: str = "horizontal"
    tabs: tuple = ()


def change_layout(paragraph, direction, orientation):
    if direction not in ("natural", "ltr", "rtl"):
        raise ValueError("unknown direction")
    if orientation not in ("horizontal", "vertical"):
        raise ValueError("unknown orientation")
    return replace(paragraph, direction=direction, orientation=orientation)


def add_tab(paragraph, position, alignment, *, in_table=False):
    if in_table:
        raise ValueError("table-cell tab stop unsupported")
    if type(position) not in (int, float) or not isfinite(position) or position < 0:
        raise ValueError("invalid position")
    if alignment not in ("left", "center", "right", "decimal"):
        raise ValueError("invalid alignment")
    tabs = dict(paragraph.tabs)
    tabs[position] = alignment
    return replace(paragraph, tabs=tuple(sorted(tabs.items())))


class LayoutPolicy(unittest.TestCase):
    def test_logical_text_preserved(self):
        p = Paragraph("العربية A\u200dB \u200c 123")
        q = change_layout(p, "rtl", "vertical")
        self.assertEqual(p.text.encode(), q.text.encode())

    def test_tab_types_and_order(self):
        p = Paragraph("text")
        for i, a in enumerate(("left", "center", "right", "decimal")):
            p = add_tab(p, 40 - i * 10, a)
        self.assertEqual(p.tabs, ((10, "decimal"), (20, "right"), (30, "center"), (40, "left")))

    def test_cell_rejected(self):
        p = Paragraph("text")
        with self.assertRaises(ValueError):
            add_tab(p, 10, "left", in_table=True)
        self.assertEqual(p.tabs, ())

    def test_replace_existing_stop(self):
        p = add_tab(Paragraph("text"), 10, "left")
        self.assertEqual(add_tab(p, 10, "right").tabs, ((10, "right"),))

    def test_invalid_position(self):
        for position in (-1, float("nan"), float("inf"), True):
            with self.subTest(position=position), self.assertRaises(ValueError):
                add_tab(Paragraph("text"), position, "left")

    def test_invalid_alignment(self):
        with self.assertRaises(ValueError):
            add_tab(Paragraph("text"), 10, "unknown")

    def test_invalid_direction(self):
        with self.assertRaises(ValueError):
            change_layout(Paragraph("text"), "unknown", "horizontal")


if __name__ == "__main__":
    unittest.main()
