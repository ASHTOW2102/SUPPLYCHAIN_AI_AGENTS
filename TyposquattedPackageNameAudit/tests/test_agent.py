import unittest

from agent import audit


class TestTyposquattedPackageNameAudit(unittest.TestCase):
    def test_flags_close_typo(self):
        findings = audit([{"name": "reqeusts"}], ["requests"])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_exact_match(self):
        findings = audit([{"name": "requests"}], ["requests"])
        self.assertEqual(findings, [])

    def test_no_finding_for_unrelated_name(self):
        findings = audit([{"name": "numpy"}], ["requests"])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
