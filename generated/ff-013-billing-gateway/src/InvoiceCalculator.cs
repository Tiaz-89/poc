namespace BillingGateway;

/// <summary>Computes invoice totals including tax.</summary>
public class InvoiceCalculator
{
    public decimal CalculateTotal(decimal subtotal, decimal taxRate)
    {
        if (taxRate < 0 || taxRate > 1)
        {
            throw new ArgumentOutOfRangeException(nameof(taxRate));
        }

        return Math.Round(subtotal * (1 + taxRate), 2, MidpointRounding.AwayFromZero);
    }
}
