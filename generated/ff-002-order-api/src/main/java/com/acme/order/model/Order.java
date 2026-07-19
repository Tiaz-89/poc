package com.acme.order.model;

import java.math.BigDecimal;

/** Represents a customer order. */
public class Order {

    private final String orderId;
    private final BigDecimal total;

    public Order(String orderId, BigDecimal total) {
        this.orderId = orderId;
        this.total = total;
    }

    public String getOrderId() {
        return orderId;
    }

    /** Total order amount. NOTE: there is no getNetTotal() — see ORD-882. */
    public BigDecimal getTotal() {
        return total;
    }
}
