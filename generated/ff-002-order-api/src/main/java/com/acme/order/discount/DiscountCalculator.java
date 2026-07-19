package com.acme.order.discount;

import com.acme.order.model.Order;

import java.math.BigDecimal;
import java.math.RoundingMode;

/**
 * Calculates discounts for an order (ORD-882).
 *
 * NOTE: this class currently fails `mvn compile`:
 *   1. order.getNetTotal() does not exist on Order -> use order.getTotal()
 *   2. assigning a BigDecimal to a double is a type error -> keep BigDecimal
 *      arithmetic throughout (do not widen to double).
 */
public class DiscountCalculator {

    private static final BigDecimal HUNDRED = BigDecimal.valueOf(100);

    /** Apply a percentage discount (e.g. 10 == 10% off) to the order total. */
    public BigDecimal applyPercentageDiscount(Order order, BigDecimal percentOff) {
        validate(order, percentOff);

        // --- COMPILE ERROR #1 -------------------------------------------
        // symbol:   method getNetTotal()
        // location: variable order of type com.acme.order.model.Order
        BigDecimal netTotal = order.getNetTotal();

        BigDecimal discountFactor = HUNDRED.subtract(percentOff)
                .divide(HUNDRED, 4, RoundingMode.HALF_UP);

        return netTotal.multiply(discountFactor).setScale(2, RoundingMode.HALF_UP);
    }

    /** Apply a flat-amount discount to the order total. */
    public double applyFlatDiscount(Order order, BigDecimal flatAmount) {
        BigDecimal total = order.getTotal();

        // --- COMPILE ERROR #2 -------------------------------------------
        // incompatible types: java.math.BigDecimal cannot be converted to double
        double discounted = total.subtract(flatAmount);

        return discounted;
    }

    private void validate(Order order, BigDecimal percentOff) {
        if (order == null) {
            throw new IllegalArgumentException("order must not be null");
        }
        if (percentOff.compareTo(BigDecimal.ZERO) < 0
                || percentOff.compareTo(HUNDRED) > 0) {
            throw new IllegalArgumentException("percentOff must be between 0 and 100");
        }
    }
}
