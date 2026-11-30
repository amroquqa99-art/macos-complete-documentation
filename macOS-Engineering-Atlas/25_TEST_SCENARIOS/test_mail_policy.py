"""Independent message projection and submission policy, not Apple Mail runtime."""
import unittest


def query_messages(messages, conditions, *, match_all=True):
    conditions = tuple(conditions)
    if not conditions:
        raise ValueError("explicit conditions required")
    matcher = all if match_all else any
    return tuple(key for key, message in messages.items()
                 if matcher(condition(message) for condition in conditions))


def cancel_submission(state):
    if state not in {"queued", "scheduled", "submitting", "uncertain", "accepted"}:
        raise ValueError("unknown queue state")
    return "cancelled" if state in {"queued", "scheduled"} else state


def final_data_state(reply):
    if reply is None:
        return "uncertain"
    if reply == 250:
        return "accepted"
    if type(reply) is int and 400 <= reply < 500:
        return "temporary_failure"
    if type(reply) is int and 500 <= reply < 600:
        return "permanent_failure"
    raise ValueError("unexpected final DATA response")


class MailPolicy(unittest.TestCase):
    def test_query_preserves_source(self):
        source = {"a": {"flag": True}, "b": {"flag": False}}
        self.assertEqual(query_messages(source, [lambda m: m["flag"]]), ("a",))
        self.assertEqual(set(source), {"a", "b"})

    def test_any_all(self):
        source = {"a": {"flag": True}, "b": {"flag": False}}
        predicates = [lambda m: m["flag"], lambda m: not m["flag"]]
        self.assertEqual(query_messages(source, predicates), ())
        self.assertEqual(query_messages(source, predicates, match_all=False), ("a", "b"))

    def test_cancel_only_before_submission(self):
        for state in ("queued", "scheduled"):
            self.assertEqual(cancel_submission(state), "cancelled")
        for state in ("submitting", "uncertain", "accepted"):
            self.assertEqual(cancel_submission(state), state)

    def test_final_response(self):
        self.assertEqual(final_data_state(250), "accepted")
        self.assertEqual(final_data_state(451), "temporary_failure")
        self.assertEqual(final_data_state(550), "permanent_failure")
        self.assertEqual(final_data_state(None), "uncertain")

    def test_unexpected_response(self):
        with self.assertRaises(ValueError):
            final_data_state(354)


if __name__ == "__main__":
    unittest.main()
