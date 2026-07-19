"""Settlement processing with retry logic (PAY-1492)."""
from tenacity import retry, stop_after_attempt, wait_exponential


class SettlementProcessor:
    """Submits settlements to the payment gateway, retrying on failure."""

    def __init__(self, gateway_client):
        self.gateway_client = gateway_client

    @retry(stop=stop_after_attempt(3),
           wait=wait_exponential(multiplier=1, min=2, max=10))
    def process(self, settlement_id: str, amount: float) -> dict:
        """Submit a settlement, retrying transient gateway errors."""
        return self.gateway_client.submit(settlement_id, amount)
