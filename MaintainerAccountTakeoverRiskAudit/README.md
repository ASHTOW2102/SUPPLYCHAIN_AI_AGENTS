# MaintainerAccountTakeoverRiskAudit

Flags package maintainer accounts that lack two-factor authentication on a package with wide reach, a prime account-takeover target.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
