"""Independent asset policy, not Apple Photos or an actual file store."""
import unittest


def deletion_plan(asset, album, kind, *, confirmed):
    if not asset or kind not in {"ordinary", "smart", "library"}:
        raise ValueError("explicit asset and scope required")
    if kind == "ordinary":
        if not album:
            raise ValueError("album identity required")
        return ("remove_membership", asset, album)
    if confirmed is not True:
        return ("cancel", asset)
    return ("trash_asset", asset)


def managed_after_consolidation(*, copy_verified, metadata_committed):
    return copy_verified is True and metadata_committed is True


def eligible_for_cloud(*, system_library, managed, sync_enabled):
    return all(value is True for value in (system_library, managed, sync_enabled))


def export_plan(*, live, xmp):
    if type(live) is not bool or type(xmp) is not bool:
        raise ValueError("explicit export options required")
    return ("original_image",) + (("original_video",) if live else ()) + (
        ("xmp_sidecar",) if xmp else ())


class PhotosLibraryPolicy(unittest.TestCase):
    def test_ordinary_album_membership_only(self):
        self.assertEqual(deletion_plan("a", "album", "ordinary", confirmed=True),
                         ("remove_membership", "a", "album"))

    def test_destructive_scope_requires_confirmation(self):
        for kind in ("smart", "library"):
            self.assertEqual(deletion_plan("a", None, kind, confirmed=False),
                             ("cancel", "a"))
            self.assertEqual(deletion_plan("a", None, kind, confirmed=True),
                             ("trash_asset", "a"))

    def test_consolidation_atomic_gate(self):
        for verified in (True, False, None):
            for committed in (True, False, None):
                self.assertEqual(managed_after_consolidation(
                    copy_verified=verified, metadata_committed=committed),
                    verified is True and committed is True)

    def test_cloud_eligibility(self):
        args = dict(system_library=True, managed=True, sync_enabled=True)
        self.assertTrue(eligible_for_cloud(**args))
        for key in args:
            self.assertFalse(eligible_for_cloud(**(args | {key: False})))

    def test_export_plan(self):
        self.assertEqual(export_plan(live=True, xmp=True),
                         ("original_image", "original_video", "xmp_sidecar"))
        self.assertEqual(export_plan(live=False, xmp=False), ("original_image",))
        with self.assertRaises(ValueError):
            export_plan(live=None, xmp=True)


if __name__ == "__main__":
    unittest.main()
