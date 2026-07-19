package com.acme.analytics;

import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.IntStream;
import java.util.stream.Stream;

import static org.junit.jupiter.api.Assertions.assertEquals;

/**
 * Representative slice of the ~400 aggregation unit tests added in
 * analytics-core build #1330. Each parameterised case loads its own class
 * via JUnit's dynamic test infrastructure, which is what drives Metaspace
 * usage up under the default JVM settings (see repro.md).
 */
class AggregationTest {

    static Stream<Integer> sizes() {
        // 400 distinct input sizes -> 400 generated test invocations,
        // mirroring the scale of the real suite.
        return IntStream.rangeClosed(1, 400).boxed();
    }

    @ParameterizedTest
    @MethodSource("sizes")
    void averageOfNConsecutiveIntegers(int n) {
        Aggregator agg = new Aggregator();

        List<Double> values = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            values.add((double) i);
        }

        double expected = (n + 1) / 2.0;
        assertEquals(expected, agg.average(values), 1e-9);
    }
}
