# ff-003 — reproduction notes

**Pipeline:** web-dashboard

## Reproduce the original failure

```bash
npm ci
```

## Root cause

ERESOLVE: react-router-dom@6 needs react>=18, project has react@17.0.2

## Suggested fix

Upgrade react and react-dom to ^18 in package.json (react-router-dom@6 requires React 18+).
