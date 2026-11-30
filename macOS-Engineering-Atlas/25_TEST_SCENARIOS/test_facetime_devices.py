"""Candidate media policy; not Apple runtime tests."""
from dataclasses import dataclass, replace
import unittest


@dataclass(frozen=True)
class AudioState:
    muted: bool = False
    receiving: bool = True
    output_volume: int = 50

    def mute_input(self):
        return replace(self, muted=True)

    def outgoing(self):
        return not self.muted


def live_photo_allowed(*, local_opt_in, remote_opt_in, photos_initialized, video_active):
    return all(value is True for value in (
        local_opt_in, remote_opt_in, photos_initialized, video_active))


def edge_light_available(*, apple_silicon, macos_version):
    return apple_silicon is True and macos_version >= (26, 2)


def virtual_background_allowed(*, supported, large_overlay):
    return supported is True and large_overlay is False


def handoff_old_session_released(*, acknowledged, new_session_ready):
    return acknowledged is True and new_session_ready is True


def captions_ready(*, apple_silicon, language_supported, assets_installed):
    return all(value is True for value in (
        apple_silicon, language_supported, assets_installed))


class FaceTimeDevicePolicy(unittest.TestCase):
    def test_mute_does_not_change_output(self):
        original = AudioState()
        muted = original.mute_input()
        self.assertFalse(muted.outgoing())
        self.assertTrue(muted.receiving)
        self.assertEqual(muted.output_volume, original.output_volume)

    def test_capture_bilateral_gate(self):
        args = dict(local_opt_in=True, remote_opt_in=True,
                    photos_initialized=True, video_active=True)
        self.assertTrue(live_photo_allowed(**args))
        for key in args:
            self.assertFalse(live_photo_allowed(**(args | {key: False})))
            self.assertFalse(live_photo_allowed(**(args | {key: None})))

    def test_edge_light_version(self):
        self.assertFalse(edge_light_available(apple_silicon=True, macos_version=(26, 1)))
        self.assertTrue(edge_light_available(apple_silicon=True, macos_version=(26, 2)))
        self.assertFalse(edge_light_available(apple_silicon=False, macos_version=(27, 0)))

    def test_overlay_conflict(self):
        self.assertTrue(virtual_background_allowed(supported=True, large_overlay=False))
        self.assertFalse(virtual_background_allowed(supported=True, large_overlay=True))
        self.assertFalse(virtual_background_allowed(supported=True, large_overlay=None))

    def test_handoff_and_captions_fail_closed(self):
        self.assertTrue(handoff_old_session_released(acknowledged=True, new_session_ready=True))
        self.assertFalse(handoff_old_session_released(acknowledged=False, new_session_ready=True))
        self.assertFalse(handoff_old_session_released(acknowledged=True, new_session_ready=False))
        args = dict(apple_silicon=True, language_supported=True, assets_installed=True)
        self.assertTrue(captions_ready(**args))
        for key in args:
            self.assertFalse(captions_ready(**(args | {key: False})))


if __name__ == "__main__":
    unittest.main()
