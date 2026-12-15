# BuildProvenanceMissingAudit

Flags release artifacts that have no attached build-provenance attestation linking them back to the source commit and build system.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
