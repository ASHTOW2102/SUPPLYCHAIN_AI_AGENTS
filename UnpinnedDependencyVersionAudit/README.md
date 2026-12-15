# UnpinnedDependencyVersionAudit

Flags dependencies declared with a loose or floating version constraint, letting an unreviewed new release install silently.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
