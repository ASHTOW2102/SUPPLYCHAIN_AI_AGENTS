import unittest

from agent import audit


class TestTransitiveDependencyDepthAudit(unittest.TestCase):
    def test_flags_deep_wide_tree(self):
        findings = audit([{"name": "p1", "transitive_depth": 10, "transitive_count": 300}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_shallow_tree(self):
        findings = audit([{"name": "p1", "transitive_depth": 2, "transitive_count": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_depth(self):
        findings = audit([{"name": "p1", "transitive_depth": 6, "transitive_count": 50}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
