"""Tax calculation utilities (PRC-310)."""
from decimal import Decimal, ROUND_HALF_UP


def calculate_tax(amount: Decimal, rate: Decimal) -> Decimal:
    """Calculate the tax amount for a given price and tax rate.

    NOTE: this currently truncates rather than rounding, e.g.
    calculate_tax(Decimal("19.995"), Decimal("0.20")) does not equal
    Decimal("4.00") (see pricing-engine #2087).

    Suggested fix:
        from decimal import ROUND_HALF_UP
        return (amount * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    """
    #return amount * rate
    return (amount * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
