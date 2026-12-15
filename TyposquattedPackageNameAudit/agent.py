"""Audit dependency names for likely typosquatting of popular packages."""
from typing import Any


def _levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return prev[-1]


def audit(dependencies: list[dict[str, Any]], popular_packages: list[str]) -> list[dict[str, str]]:
    findings = []
    for dependency in dependencies:
        name = dependency.get("name", "<unknown>")
        if name in popular_packages:
            continue
        for popular in popular_packages:
            distance = _levenshtein(name, popular)
            if 0 < distance <= 2 and abs(len(name) - len(popular)) <= 2:
                findings.append({
                    "severity": "high",
                    "issue": f"Dependency '{name}' closely resembles popular package '{popular}' (possible typosquat).",
                })
                break
    return findings
