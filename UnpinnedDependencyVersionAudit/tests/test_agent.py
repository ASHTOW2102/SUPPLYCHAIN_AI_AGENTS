import unittest

from agent import audit


class TestUnpinnedDependencyVersionAudit(unittest.TestCase):
    def test_flags_direct_floating_dependency(self):
        findings = audit([{"name": "d1", "version_spec": ">=1.0", "is_direct": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_pinned_version(self):
        findings = audit([{"name": "d1", "version_spec": "==1.2.3", "is_direct": True}])
        self.assertEqual(findings, [])

    def test_medium_for_transitive_floating(self):
        findings = audit([{"name": "d1", "version_spec": "^2.0", "is_direct": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
