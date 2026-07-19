package com.acme.analytics;

import java.util.List;

/** Simple numeric aggregation helpers used across analytics-core. */
public class Aggregator {

    public double sum(List<Double> values) {
        double total = 0;
        for (double v : values) {
            total += v;
        }
        return total;
    }

    public double average(List<Double> values) {
        if (values.isEmpty()) {
            return 0;
        }
        return sum(values) / values.size();
    }

    public double max(List<Double> values) {
        return values.stream().mapToDouble(Double::doubleValue).max().orElse(0);
    }
}
