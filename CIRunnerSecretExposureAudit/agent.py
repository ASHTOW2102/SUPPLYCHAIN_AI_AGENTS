"""Audit CI pipeline configs for secret exposure to untrusted contexts."""
from typing import Any


def audit(pipelines: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for pipeline in pipelines:
        name = pipeline.get("name", "<unknown>")
        exposes_secrets_to_fork_prs = pipeline.get("exposes_secrets_to_fork_prs", False)
        requires_approval_for_fork_prs = pipeline.get("requires_approval_for_fork_prs", False)

        if exposes_secrets_to_fork_prs and not requires_approval_for_fork_prs:
            findings.append({
                "severity": "high",
                "issue": f"Pipeline '{name}' exposes secrets to fork PRs without requiring approval.",
            })
        elif exposes_secrets_to_fork_prs:
            findings.append({
                "severity": "medium",
                "issue": f"Pipeline '{name}' exposes secrets to fork PRs, gated by manual approval.",
            })
    return findings
