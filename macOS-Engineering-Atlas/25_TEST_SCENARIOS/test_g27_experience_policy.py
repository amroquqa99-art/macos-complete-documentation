"""Independent candidate budget and acceptance checks; not Apple runtime evidence."""
import math
import unittest

def frame_report(interval_ms, refresh_hz):
    if type(refresh_hz) not in (int, float) or not math.isfinite(refresh_hz) or refresh_hz <= 0:
        raise ValueError("positive fixed refresh required")
    data = tuple(interval_ms)
    if not data or any(type(x) not in (int, float) or not math.isfinite(x) or x <= 0 for x in data):
        raise ValueError("positive finite intervals required")
    period = 1000 / refresh_hz
    ordered = sorted(data)
    def percentile(q):
        return ordered[math.ceil(q * len(ordered)) - 1]
    return dict(p50=percentile(.50), p95=percentile(.95), p99=percentile(.99),
                missed_interval_fraction=sum(x > 1.5 * period for x in data) / len(data), period=period)

def passes_candidate_budget(report):
    return (report["p95"] <= 1.1 * report["period"]
            and report["p99"] <= 2 * report["period"]
            and report["missed_interval_fraction"] <= .01)

def may_accept(*, scoped_evidence, mac_capture, linux_capture, behavior, performance, rollback, review):
    return all(x is True for x in (scoped_evidence, mac_capture, linux_capture, behavior, performance, rollback, review))

class ExperiencePolicy(unittest.TestCase):
    def test_fixed_refresh_good(self):
        for hz in (60, 120):
            self.assertTrue(passes_candidate_budget(frame_report([1000/hz]*120, hz)))

    def test_hitch_regression(self):
        self.assertFalse(passes_candidate_budget(frame_report([1000/60]*90+[50]*10, 60)))

    def test_invalid_input(self):
        for data, hz in (([],60),([0],60),([float("nan")],60),([16],0),([True],60),([16],True)):
            with self.assertRaises(ValueError):
                frame_report(data, hz)

    def test_no_acceptance_on_ci_alone(self):
        gates = dict(scoped_evidence=True, mac_capture=True, linux_capture=True, behavior=True, performance=True, rollback=True, review=True)
        self.assertTrue(may_accept(**gates))
        for key in gates:
            for denied in (False, None, 1):
                self.assertFalse(may_accept(**(gates | {key:denied})))

if __name__ == "__main__":
    unittest.main()
