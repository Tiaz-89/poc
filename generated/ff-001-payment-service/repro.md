# ff-001 — reproduction notes

**Pipeline:** payment-service

## Reproduce the original failure

```bash
pip install -r requirements.txt && python3 -m pytest tests/ -v
```

## Root cause

ModuleNotFoundError: No module named 'tenacity'

## Suggested fix

Add `tenacity==8.2.3` to requirements.txt (uncomment the line in requirements.txt).
