import unittest

from agent import audit


class TestBuildProvenanceMissingAudit(unittest.TestCase):
    def test_flags_public_release_without_provenance(self):
        findings = audit([{"name": "a1", "has_provenance": False, "is_public_release": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_provenance_present(self):
        findings = audit([{"name": "a1", "has_provenance": True, "is_public_release": True}])
        self.assertEqual(findings, [])

    def test_low_for_internal_artifact(self):
        findings = audit([{"name": "a1", "has_provenance": False, "is_public_release": False}])
        self.assertEqual(findings[0]["severity"], "low")


if __name__ == "__main__":
    unittest.main()
