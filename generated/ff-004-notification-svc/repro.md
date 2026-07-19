# ff-004 — reproduction notes

**Pipeline:** notification-svc

## Reproduce the original failure

```bash
docker build -t acme/notification-svc:0.9.4 .
```

## Root cause

Base image tag python:3.12-slim-buster does not exist

## Suggested fix

Change `FROM python:3.12-slim-buster` to `FROM python:3.12-slim-bookworm` in the Dockerfile.
