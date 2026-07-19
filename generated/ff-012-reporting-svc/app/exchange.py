"""Currency exchange rate utilities (reporting-svc)."""
import requests

FX_API_URL = "https://api.fx.example.com/latest"


def get_rate(base: str, quote: str) -> float:
    """Fetch the current exchange rate from the live FX API.

    NOTE (reporting-svc #1990): this hits a live external API, which makes
    tests/test_exchange.py::test_convert_usd_eur intermittently fail with
    requests.exceptions.ConnectTimeout. Suggested fix: mock this call in
    tests (see tests/test_exchange_mocked.py).
    """
    resp = requests.get(FX_API_URL, params={"base": base, "symbols": quote}, timeout=5)
    resp.raise_for_status()
    data = resp.json()
    return data["rates"][quote]


def convert(amount: float, base: str, quote: str) -> float:
    rate = get_rate(base, quote)
    return round(amount * rate, 2)
