from decimal import Decimal

from app.tax import calculate_tax


def test_zero_rate():
    assert calculate_tax(Decimal("100.00"), Decimal("0.00")) == Decimal("0.00")


def test_standard_rate():
    assert calculate_tax(Decimal("100.00"), Decimal("0.20")) == Decimal("20.00")


def test_rounding_half_up():
    result = calculate_tax(Decimal("19.995"), Decimal("0.20"))
    assert result == Decimal("4.00")
