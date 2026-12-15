"""Audit package maintainer accounts for account-takeover risk."""
from typing import Any


def audit(maintainers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for maintainer in maintainers:
        username = maintainer.get("username", "<unknown>")
        has_2fa = maintainer.get("has_2fa", False)
        downstream_dependents = maintainer.get("downstream_dependents", 0)

        if not has_2fa and downstream_dependents > 1000:
            findings.append({
                "severity": "high",
                "issue": f"Maintainer '{username}' lacks 2FA on a package with {downstream_dependents} downstream dependents.",
            })
        elif not has_2fa:
            findings.append({
                "severity": "low",
                "issue": f"Maintainer '{username}' lacks 2FA.",
            })
    return findings
