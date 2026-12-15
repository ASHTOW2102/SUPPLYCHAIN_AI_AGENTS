"""Audit published package versions for missing signatures."""
from typing import Any


def audit(releases: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for release in releases:
        name = release.get("name", "<unknown>")
        version = release.get("version", "<unknown>")
        is_signed = release.get("is_signed", False)
        download_count = release.get("download_count", 0)

        if not is_signed:
            severity = "high" if download_count > 10000 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"'{name}@{version}' was published without a verifiable signature.",
            })
    return findings
