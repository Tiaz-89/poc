# ff-012 — reproduction notes

**Pipeline:** reporting-svc

## Reproduce the original failure

```bash
python3 -m pytest tests/ -v
```

## Root cause

test_convert_usd_eur hits live FX API -> ConnectTimeout (flaky)

## Suggested fix

Mock the requests.get call (see tests/test_exchange_mocked.py) so tests are deterministic and offline.
