"""Audit dependencies for license-compatibility conflicts."""
from typing import Any

COPYLEFT_LICENSES = {"GPL-3.0", "AGPL-3.0", "GPL-2.0"}


def audit(dependencies: list[dict[str, Any]], project_license: str) -> list[dict[str, str]]:
    findings = []
    permissive_project = project_license not in COPYLEFT_LICENSES
    for dependency in dependencies:
        name = dependency.get("name", "<unknown>")
        license_name = dependency.get("license", "unknown")

        if license_name in COPYLEFT_LICENSES and permissive_project:
            findings.append({
                "severity": "high",
                "issue": f"Dependency '{name}' is {license_name}, incompatible with project license '{project_license}'.",
            })
        elif license_name == "unknown":
            findings.append({
                "severity": "medium",
                "issue": f"Dependency '{name}' has no identifiable license.",
            })
    return findings
