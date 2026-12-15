"""Audit dependency trees for excessive transitive depth."""
from typing import Any


def audit(packages: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for package in packages:
        name = package.get("name", "<unknown>")
        transitive_depth = package.get("transitive_depth", 0)
        transitive_count = package.get("transitive_count", 0)

        if transitive_depth >= 8 and transitive_count >= 200:
            findings.append({
                "severity": "high",
                "issue": f"'{name}' pulls in {transitive_count} transitive dependencies at depth {transitive_depth}.",
            })
        elif transitive_depth >= 5:
            findings.append({
                "severity": "medium",
                "issue": f"'{name}' has a transitive dependency depth of {transitive_depth}.",
            })
    return findings
