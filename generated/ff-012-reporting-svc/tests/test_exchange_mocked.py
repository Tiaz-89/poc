"""Suggested fix for reporting-svc #1990: mock the HTTP call."""
from unittest.mock import patch, MagicMock

from app.exchange import convert, get_rate


@patch("app.exchange.requests.get")
def test_get_rate_mocked(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"rates": {"EUR": 0.92}}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    rate = get_rate("USD", "EUR")

    assert rate == 0.92
    mock_get.assert_called_once()


@patch("app.exchange.requests.get")
def test_convert_usd_eur_mocked(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = {"rates": {"EUR": 0.92}}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    assert convert(100, "USD", "EUR") == 92.0
