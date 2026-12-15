# CIRunnerSecretExposureAudit

Flags CI pipeline configurations that expose secrets to untrusted contexts, such as pull requests from forks.

## Usage

```python
from agent import audit

findings = audit([...])
```

## Tests

```bash
python -m unittest discover -s tests
```
