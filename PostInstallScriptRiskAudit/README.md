# PostInstallScriptRiskAudit

Flags dependencies that run arbitrary post-install scripts, a common vector for injecting malicious code during installation.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
