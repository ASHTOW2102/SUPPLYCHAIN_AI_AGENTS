import unittest

from agent import audit


class TestStaleSBOMAudit(unittest.TestCase):
    def test_flags_very_stale_sbom(self):
        findings = audit([{"name": "p1", "sbom_age_days": 120, "days_since_last_dependency_change": 5}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fresh(self):
        findings = audit([{"name": "p1", "sbom_age_days": 2, "days_since_last_dependency_change": 10}])
        self.assertEqual(findings, [])

    def test_medium_for_moderately_stale(self):
        findings = audit([{"name": "p1", "sbom_age_days": 45, "days_since_last_dependency_change": 5}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
