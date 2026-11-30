"""Independent lifecycle policy, not Apple Messages or a network implementation."""
import unittest
from dataclasses import dataclass, replace
from datetime import timedelta


@dataclass(frozen=True)
class Message:
    transport: str
    owned: bool
    edit_count: int = 0
    state: str = "sent"

    def eligible(self, age, *, edit):
        if not isinstance(age, timedelta) or age < timedelta(0):
            return False
        if self.transport != "imessage" or self.owned is not True:
            return False
        if self.state != "sent":
            return False
        # Conservative candidate: exact deadline inclusivity is not measured.
        limit = timedelta(minutes=15 if edit else 2)
        return age < limit and (not edit or 0 <= self.edit_count < 5)

    def edit(self, age):
        if not self.eligible(age, edit=True):
            raise ValueError("edit not eligible")
        return replace(self, edit_count=self.edit_count + 1)

    def retract(self, age):
        if not self.eligible(age, edit=False):
            raise ValueError("retraction not eligible")
        return replace(self, state="retracted")


def local_delete_scope(*, sync_enabled):
    return ("own_devices",) if sync_enabled is True else ("own_local_device",)


def cancel_scheduled(*, acknowledged, before_deadline):
    if acknowledged is True and before_deadline is True:
        return "cancelled"
    return "unconfirmed"


class MessagesLifecyclePolicy(unittest.TestCase):
    def test_retraction_deadline(self):
        message = Message("imessage", True)
        self.assertEqual(message.retract(timedelta(seconds=119)).state, "retracted")
        for age in (120, 121, -1):
            self.assertFalse(message.eligible(timedelta(seconds=age), edit=False))

    def test_edit_count_and_deadline(self):
        message = Message("imessage", True)
        for _ in range(5):
            message = message.edit(timedelta(seconds=899))
        self.assertEqual(message.edit_count, 5)
        with self.assertRaises(ValueError):
            message.edit(timedelta(seconds=899))
        self.assertFalse(Message("imessage", True).eligible(
            timedelta(minutes=15), edit=True))

    def test_transport_and_ownership(self):
        for transport in ("sms", "mms", "rcs", "unknown"):
            self.assertFalse(Message(transport, True).eligible(timedelta(0), edit=True))
        self.assertFalse(Message("imessage", False).eligible(timedelta(0), edit=False))
        self.assertFalse(Message("imessage", True, state="retracted").eligible(
            timedelta(0), edit=True))

    def test_local_delete_never_targets_recipient(self):
        self.assertEqual(local_delete_scope(sync_enabled=True), ("own_devices",))
        self.assertEqual(local_delete_scope(sync_enabled=False), ("own_local_device",))

    def test_cancellation_requires_ack(self):
        self.assertEqual(cancel_scheduled(acknowledged=True, before_deadline=True),
                         "cancelled")
        for ack, before in ((False, True), (True, False), (None, True)):
            self.assertEqual(cancel_scheduled(acknowledged=ack, before_deadline=before),
                             "unconfirmed")


if __name__ == "__main__":
    unittest.main()
