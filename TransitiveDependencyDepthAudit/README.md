# TransitiveDependencyDepthAudit

Flags dependency trees whose transitive depth has grown large enough that no one realistically reviews the full closure.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
