import unittest

from agent import audit


class TestUnsignedPackagePublishAudit(unittest.TestCase):
    def test_flags_unsigned_popular_package(self):
        findings = audit([{"name": "p1", "version": "1.0", "is_signed": False, "download_count": 50000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_signed(self):
        findings = audit([{"name": "p1", "version": "1.0", "is_signed": True, "download_count": 50000}])
        self.assertEqual(findings, [])

    def test_medium_for_unsigned_low_download(self):
        findings = audit([{"name": "p1", "version": "1.0", "is_signed": False, "download_count": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
