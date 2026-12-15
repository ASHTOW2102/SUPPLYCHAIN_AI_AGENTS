import unittest

from agent import audit


class TestPostInstallScriptRiskAudit(unittest.TestCase):
    def test_flags_new_maintainer_with_script(self):
        findings = audit([{"name": "d1", "has_postinstall_script": True, "is_new_maintainer": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_without_script(self):
        findings = audit([{"name": "d1", "has_postinstall_script": False}])
        self.assertEqual(findings, [])

    def test_medium_for_niche_package_with_script(self):
        findings = audit([{"name": "d1", "has_postinstall_script": True, "is_widely_used": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
