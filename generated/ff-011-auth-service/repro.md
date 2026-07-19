# ff-011 — reproduction notes

**Pipeline:** auth-service

## Reproduce the original failure

```bash
python3 -m pytest --cov=app --cov-report=term --cov-fail-under=85
```

## Root cause

Total coverage 79.49% < 85% gate (app/tokens.py only 71%)

## Suggested fix

Add tests/test_tokens_extra.py (refresh-token + expired/invalid-token branches) to push app/tokens.py coverage above 85%.
