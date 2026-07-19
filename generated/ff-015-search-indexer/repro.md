# ff-015 — reproduction notes

**Pipeline:** search-indexer

## Reproduce the original failure

```bash
python3 -m pytest tests/integration -v
```

## Root cause

ELASTIC_URL env var not set -> KeyError in load_settings()

## Suggested fix

export ELASTIC_URL=http://localhost:9200 in the stage, and change load_settings() to use os.environ.get(...) with a safe default.
