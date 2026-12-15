import unittest

from agent import audit


class TestLicenseComplianceConflictAudit(unittest.TestCase):
    def test_flags_copyleft_in_permissive_project(self):
        findings = audit([{"name": "d1", "license": "GPL-3.0"}], "MIT")
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_compatible_license(self):
        findings = audit([{"name": "d1", "license": "MIT"}], "MIT")
        self.assertEqual(findings, [])

    def test_medium_for_unknown_license(self):
        findings = audit([{"name": "d1", "license": "unknown"}], "MIT")
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
