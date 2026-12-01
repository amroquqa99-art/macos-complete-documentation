"""G27-04 candidate contract checks; no reference runtime or shader measurement."""
import json
import pathlib
import unittest
import math

ROOT = pathlib.Path(__file__).resolve().parents[1]

def validate_token(t):
    if t["status"] == "UNKNOWN":
        return all(t[k] is None for k in ("value", "capture_sha256", "configuration", "method", "sample_count", "uncertainty"))
    if t["status"] != "MEASURED":
        return False
    digest = t["capture_sha256"]
    return (t["value"] is not None and isinstance(digest, str) and len(digest)==64
            and all(c in "0123456789abcdef" for c in digest)
            and bool(t["configuration"]) and bool(t["method"])
            and type(t["sample_count"]) is int and t["sample_count"] > 0
            and t["uncertainty"] is not None)

def material(*, authorized, shader, reduce_transparency, pressure):
    if authorized is not True or shader is not True or reduce_transparency is True:
        return "opaque"
    if pressure not in ("normal", "sustained", "critical"):
        raise ValueError("unknown pressure")
    return {"normal":"full", "sustained":"reduced", "critical":"opaque"}[pressure]

def latency(input_ms, presented_ms, *, clocks_verified):
    if clocks_verified is not True:
        raise ValueError("unrelated clocks")
    if any(type(x) not in (int,float) or not math.isfinite(x) for x in (input_ms,presented_ms)) or presented_ms < input_ms:
        raise ValueError("invalid times")
    return presented_ms-input_ms

class CalibrationPolicy(unittest.TestCase):
    def test_register_unknown_and_unique(self):
        data=json.loads((ROOT/"23_DESIGN_TOKENS/g27-reference-calibration.json").read_text())
        tokens=data["tokens"]
        self.assertGreater(len(tokens),0)
        self.assertEqual(len({t["id"] for t in tokens}),len(tokens))
        self.assertTrue(all(validate_token(t) for t in tokens))
    def test_unknown_cannot_contain_guessed_value(self):
        data=json.loads((ROOT/"23_DESIGN_TOKENS/g27-reference-calibration.json").read_text())
        t=dict(data["tokens"][0],status="UNKNOWN",value=12)
        self.assertFalse(validate_token(t))
    def test_no_capture_no_measurement(self):
        data=json.loads((ROOT/"23_DESIGN_TOKENS/g27-reference-calibration.json").read_text())
        t=dict(data["tokens"][0],status="MEASURED",value=12)
        self.assertFalse(validate_token(t))
    def test_fallback_accessibility_and_failure(self):
        for key in ("authorized","shader"):
            args=dict(authorized=True,shader=True,reduce_transparency=False,pressure="normal")
            args[key]=False
            self.assertEqual(material(**args),"opaque")
        self.assertEqual(material(authorized=True,shader=True,reduce_transparency=True,pressure="normal"),"opaque")
    def test_quality_degradation(self):
        self.assertEqual([material(authorized=True,shader=True,reduce_transparency=False,pressure=p) for p in ("normal","sustained","critical")],["full","reduced","opaque"])
    def test_clock_domain_rejection(self):
        with self.assertRaises(ValueError):
            latency(10,20,clocks_verified=False)
        with self.assertRaises(ValueError):
            latency(20,10,clocks_verified=True)
        self.assertEqual(latency(10,20,clocks_verified=True),10)

if __name__ == "__main__":
    unittest.main()
