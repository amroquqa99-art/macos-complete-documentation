"""Independent page-list model; not a PDF implementation or macOS measurement."""
import unittest


def edit_pages(pages, *, remove=(), insert=(), gap=None):
    """Return a new sequence; gap indexes the sequence after removals."""
    pages, remove, insert = tuple(pages), tuple(remove), tuple(insert)
    if len(set(pages)) != len(pages):
        raise ValueError("page IDs must be unique")
    if len(set(remove)) != len(remove) or not set(remove).issubset(pages):
        raise ValueError("invalid selection")
    remaining = tuple(p for p in pages if p not in remove)
    if len(set(insert)) != len(insert) or set(insert).intersection(remaining):
        raise ValueError("duplicate page IDs")
    if gap is None:
        gap = len(remaining)
    if type(gap) is not int or not 0 <= gap <= len(remaining):
        raise ValueError("invalid destination")
    result = remaining[:gap] + insert + remaining[gap:]
    if not result:
        raise ValueError("empty document unsupported in candidate model")
    return result


class PageTransactions(unittest.TestCase):
    def test_insert_after_selected(self):
        self.assertEqual(edit_pages("ABC", insert=("X",), gap=2), tuple("ABXC"))

    def test_delete(self):
        self.assertEqual(edit_pages("ABC", remove=("B",)), tuple("AC"))

    def test_nonadjacent_reorder(self):
        self.assertEqual(edit_pages("ABCD", remove=("A", "C"), insert=("A", "C"), gap=2), tuple("BDAC"))

    def test_invalid_gap_preserves_original(self):
        source = ["A", "B"]
        with self.assertRaises(ValueError):
            edit_pages(source, remove=("A",), insert=("A",), gap=5)
        self.assertEqual(source, ["A", "B"])

    def test_duplicate_id_rejected(self):
        with self.assertRaises(ValueError):
            edit_pages("AB", insert=("A",))

    def test_unknown_and_empty_selection(self):
        for selected in (("Z",), ("A", "B"), ("A", "A")):
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                edit_pages("AB", remove=selected)


if __name__ == "__main__":
    unittest.main()
