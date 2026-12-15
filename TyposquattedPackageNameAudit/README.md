# TyposquattedPackageNameAudit

Flags dependency names that are suspiciously close to a well-known popular package, a common supply-chain attack vector.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
