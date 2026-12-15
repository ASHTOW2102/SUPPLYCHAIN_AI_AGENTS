# StaleSBOMAudit

Flags software bill-of-materials documents that are older than the last dependency change, meaning they no longer reflect reality.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
