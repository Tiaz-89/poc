# ff-002 — reproduction notes

**Pipeline:** order-api

## Reproduce the original failure

```bash
mvn clean compile -B
```

## Root cause

DiscountCalculator.java:42 cannot find symbol getNetTotal(); :51 BigDecimal -> double

## Suggested fix

Replace order.getNetTotal() with order.getTotal(), and keep the discount math in BigDecimal (do not assign to a double).
