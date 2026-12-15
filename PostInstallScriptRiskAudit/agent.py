"""Audit dependencies for risky post-install script execution."""
from typing import Any


def audit(dependencies: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for dependency in dependencies:
        name = dependency.get("name", "<unknown>")
        has_postinstall_script = dependency.get("has_postinstall_script", False)
        is_new_maintainer = dependency.get("is_new_maintainer", False)
        is_widely_used = dependency.get("is_widely_used", False)

        if has_postinstall_script and is_new_maintainer:
            findings.append({
                "severity": "high",
                "issue": f"'{name}' runs a post-install script and recently changed maintainers.",
            })
        elif has_postinstall_script and not is_widely_used:
            findings.append({
                "severity": "medium",
                "issue": f"'{name}' runs a post-install script and has limited adoption.",
            })
    return findings
