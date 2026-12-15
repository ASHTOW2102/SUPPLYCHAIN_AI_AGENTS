"""Audit release artifacts for missing build-provenance attestations."""
from typing import Any


def audit(artifacts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for artifact in artifacts:
        name = artifact.get("name", "<unknown>")
        has_provenance = artifact.get("has_provenance", False)
        is_public_release = artifact.get("is_public_release", False)

        if is_public_release and not has_provenance:
            findings.append({
                "severity": "high",
                "issue": f"Public release artifact '{name}' has no build-provenance attestation.",
            })
        elif not has_provenance:
            findings.append({
                "severity": "low",
                "issue": f"Artifact '{name}' has no build-provenance attestation.",
            })
    return findings
