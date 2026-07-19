# ff-013 — reproduction notes

**Pipeline:** billing-gateway

## Reproduce the original failure

```bash
dotnet restore
```

## Root cause

NU1301: 401 Unauthorized from https://nuget.acme.io/v3/index.json (expired PAT)

## Suggested fix

Set the ACME_NUGET_PAT environment variable from a fresh Jenkins credential before running dotnet restore.
