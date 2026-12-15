# LicenseComplianceConflictAudit

Flags dependencies whose license is incompatible with the project's declared distribution terms.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
