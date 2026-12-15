import unittest

from agent import audit


class TestMaintainerAccountTakeoverRiskAudit(unittest.TestCase):
    def test_flags_high_reach_without_2fa(self):
        findings = audit([{"username": "m1", "has_2fa": False, "downstream_dependents": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_2fa(self):
        findings = audit([{"username": "m1", "has_2fa": True, "downstream_dependents": 5000}])
        self.assertEqual(findings, [])

    def test_low_for_small_reach_without_2fa(self):
        findings = audit([{"username": "m1", "has_2fa": False, "downstream_dependents": 2}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
