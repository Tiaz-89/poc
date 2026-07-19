# ff-014 — reproduction notes

**Pipeline:** data-loader

## Reproduce the original failure

```bash
flake8 src/
```

## Root cause

E501 (long line), F401 (unused 'os' import), E302 (missing blank lines)

## Suggested fix

Remove `import os`, wrap the long SCHEMA_COLUMNS line under 79 chars, and add a blank line before write_text() in src/loader/io.py.
