"""Audit dependency manifests for unpinned, floating version constraints."""
from typing import Any

FLOATING_MARKERS = ("*", ">=", "^", "~", "latest")


def audit(dependencies: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for dependency in dependencies:
        name = dependency.get("name", "<unknown>")
        version_spec = dependency.get("version_spec", "")
        is_direct = dependency.get("is_direct", True)

        if any(marker in version_spec for marker in FLOATING_MARKERS):
            severity = "high" if is_direct else "medium"
            findings.append({
                "severity": severity,
                "issue": f"Dependency '{name}' uses an unpinned version spec '{version_spec}'.",
            })
    return findings
