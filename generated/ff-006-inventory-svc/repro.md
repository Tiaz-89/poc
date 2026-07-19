# ff-006 — reproduction notes

**Pipeline:** inventory-svc

## Reproduce the original failure

```bash
go build ./... && go test ./...
```

## Root cause

int64 passed where int expected; declared and not used: lockErr

## Suggested fix

Cast with int(qty) when calling decrementStock, and check/return lockErr instead of discarding it.
