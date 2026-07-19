# ff-005 — reproduction notes

**Pipeline:** pricing-engine

## Reproduce the original failure

```bash
python3 -m pytest tests/ -v
```

## Root cause

calculate_tax(19.995, 0.20) is not rounded to 4.00 (no quantize step)

## Suggested fix

Quantize the result to 2 decimals with ROUND_HALF_UP (see app/tax_fixed.py).
