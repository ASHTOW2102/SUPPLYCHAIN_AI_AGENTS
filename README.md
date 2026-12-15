# SUPPLYCHAIN_AI_AGENTS

Practical, self-contained Python agents that audit software supply-chain
security — dependency hygiene, build provenance, package integrity, and CI
pipeline risk.

Every agent exposes a single `audit(...) -> list[dict[str, str]]` function
returning findings shaped like `{"severity": ..., "issue": ...}`, and ships
with its own tests.

## Agents

| Agent | Description |
| --- | --- |

| [UnsignedPackagePublishAudit](./UnsignedPackagePublishAudit) | Flags published package versions that lack a verifiable signature or attestation, making tampering hard to detect. |
| [TransitiveDependencyDepthAudit](./TransitiveDependencyDepthAudit) | Flags dependency trees whose transitive depth has grown large enough that no one realistically reviews the full closure. |
| [StaleSBOMAudit](./StaleSBOMAudit) | Flags software bill-of-materials documents that are older than the last dependency change, meaning they no longer reflect reality. |
| [BuildProvenanceMissingAudit](./BuildProvenanceMissingAudit) | Flags release artifacts that have no attached build-provenance attestation linking them back to the source commit and build system. |
| [TyposquattedPackageNameAudit](./TyposquattedPackageNameAudit) | Flags dependency names that are suspiciously close to a well-known popular package, a common supply-chain attack vector. |
| [UnpinnedDependencyVersionAudit](./UnpinnedDependencyVersionAudit) | Flags dependencies declared with a loose or floating version constraint, letting an unreviewed new release install silently. |
| [MaintainerAccountTakeoverRiskAudit](./MaintainerAccountTakeoverRiskAudit) | Flags package maintainer accounts that lack two-factor authentication on a package with wide reach, a prime account-takeover target. |
| [LicenseComplianceConflictAudit](./LicenseComplianceConflictAudit) | Flags dependencies whose license is incompatible with the project's declared distribution terms. |
| [CIRunnerSecretExposureAudit](./CIRunnerSecretExposureAudit) | Flags CI pipeline configurations that expose secrets to untrusted contexts, such as pull requests from forks. |
| [PostInstallScriptRiskAudit](./PostInstallScriptRiskAudit) | Flags dependencies that run arbitrary post-install scripts, a common vector for injecting malicious code during installation. |
## Getting started

```bash
cd <AgentName>
python -m unittest discover -s tests
```

Each agent folder contains:
- `agent.py` — the `audit()` function
- `README.md` — what it does and how to use it
- `tests/test_agent.py` — unit tests
