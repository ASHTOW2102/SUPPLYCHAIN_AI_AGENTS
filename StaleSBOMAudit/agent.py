"""Audit SBOM freshness against the latest dependency change."""
from typing import Any


def audit(projects: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for project in projects:
        name = project.get("name", "<unknown>")
        sbom_age_days = project.get("sbom_age_days", 0)
        days_since_last_dependency_change = project.get("days_since_last_dependency_change", 0)

        if sbom_age_days > days_since_last_dependency_change and sbom_age_days > 30:
            severity = "high" if sbom_age_days > 90 else "medium"
            findings.append({
                "severity": severity,
                "issue": f"'{name}' SBOM is {sbom_age_days} days old, predating a dependency change.",
            })
    return findings
