# ff-009 — reproduction notes

**Pipeline:** storefront-ui

## Reproduce the original failure

```bash
npm ci && npm run build
```

## Root cause

Webpack can't resolve ../../utils/formatCurrency (actual file is FormatCurrency.js)

## Suggested fix

Rename src/utils/FormatCurrency.js to src/utils/formatCurrency.js (match the import casing).
