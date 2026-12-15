import unittest

from agent import audit


class TestCIRunnerSecretExposureAudit(unittest.TestCase):
    def test_flags_unapproved_exposure(self):
        findings = audit([{"name": "ci1", "exposes_secrets_to_fork_prs": True, "requires_approval_for_fork_prs": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_exposed(self):
        findings = audit([{"name": "ci1", "exposes_secrets_to_fork_prs": False}])
        self.assertEqual(findings, [])

    def test_medium_when_approval_gated(self):
        findings = audit([{"name": "ci1", "exposes_secrets_to_fork_prs": True, "requires_approval_for_fork_prs": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
