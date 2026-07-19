package com.acme.order.discount;

import com.acme.order.model.Order;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;

import static org.junit.jupiter.api.Assertions.assertEquals;

/**
 * NOTE: this test class will not compile until DiscountCalculator.java is
 * fixed (see repro.md) — `mvn clean compile` fails before tests even run,
 * exactly as in build #1142.
 */
class DiscountCalculatorTest {

    @Test
    void appliesPercentageDiscount() {
        Order order = new Order("ORD-1", new BigDecimal("100.00"));
        DiscountCalculator calc = new DiscountCalculator();

        BigDecimal result = calc.applyPercentageDiscount(order, new BigDecimal("10"));

        assertEquals(new BigDecimal("90.00"), result);
    }

    @Test
    void appliesFlatDiscount() {
        Order order = new Order("ORD-2", new BigDecimal("100.00"));
        DiscountCalculator calc = new DiscountCalculator();

        double result = calc.applyFlatDiscount(order, new BigDecimal("15.00"));

        assertEquals(85.00, result, 0.001);
    }
}
