import unittest


def policy(local, synced, pinned, online, error=None):
    # Independent conservative policy, not a File Provider implementation.
    return {
        "offline_read": local,
        "evict": local and synced and not pinned and error is None,
        "remote_confirmed": synced and error is None,
        "request_download": not local and online and error is None,
    }


class CloudPolicy(unittest.TestCase):
    def test_cloud_only_offline(self):
        self.assertFalse(policy(False, True, False, False)["offline_read"])
        self.assertFalse(policy(False, True, False, False)["request_download"])

    def test_pending_local_data(self):
        state = policy(True, False, False, False)
        self.assertTrue(state["offline_read"])
        self.assertFalse(state["evict"])
        self.assertFalse(state["remote_confirmed"])

    def test_pinned(self):
        self.assertFalse(policy(True, True, True, True)["evict"])
        self.assertTrue(policy(True, True, False, True)["evict"])

    def test_errors(self):
        for error in ("quota", "ineligible"):
            state = policy(True, False, False, True, error)
            self.assertFalse(state["evict"])
            self.assertFalse(state["remote_confirmed"])

    def test_download(self):
        self.assertTrue(policy(False, True, False, True)["request_download"])
