# ff-010 — reproduction notes

**Pipeline:** order-api-deploy

## Reproduce the original failure

```bash
bash scripts/check_rollout.sh
```

## Root cause

Pod CrashLoopBackOff: PSQLException — password authentication failed for user "order_svc"

## Suggested fix

Update the order-api-db-credentials secret in the staging namespace with the rotated Postgres password.
