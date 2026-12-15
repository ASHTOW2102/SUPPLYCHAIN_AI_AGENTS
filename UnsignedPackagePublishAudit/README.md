# UnsignedPackagePublishAudit

Flags published package versions that lack a verifiable signature or attestation, making tampering hard to detect.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
