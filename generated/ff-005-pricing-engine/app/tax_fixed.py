"""Reference implementation: rounded tax calculation (PRC-310 fix)."""
from decimal import Decimal, ROUND_HALF_UP


def calculate_tax(amount: Decimal, rate: Decimal) -> Decimal:
    """Calculate tax, rounded to 2 decimals using ROUND_HALF_UP."""
    return (amount * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
