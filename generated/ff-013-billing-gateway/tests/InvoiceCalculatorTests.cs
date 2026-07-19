using BillingGateway;
using Xunit;

namespace BillingGateway.Tests;

// NOTE: these tests can't even run until `dotnet restore` succeeds
// (see repro.md) — exactly mirroring billing-gateway build #712.
public class InvoiceCalculatorTests
{
    [Fact]
    public void CalculatesTotalWithTax()
    {
        var calc = new InvoiceCalculator();

        var total = calc.CalculateTotal(100m, 0.20m);

        Assert.Equal(120.00m, total);
    }

    [Fact]
    public void RejectsNegativeTaxRate()
    {
        var calc = new InvoiceCalculator();

        Assert.Throws<ArgumentOutOfRangeException>(() => calc.CalculateTotal(100m, -0.1m));
    }
}
