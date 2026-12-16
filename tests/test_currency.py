from decimal import Decimal

import httpx
import pytest

from app.services import currency


def test_same_currency():
    assert currency.get_exchange_rate(
        " zar ", "ZAR"
    ) == Decimal("1.0")


def test_get_exchange_rate(monkeypatch):
    def mock_get(url, timeout):
        assert url == "https://api.frankfurter.dev/v2/rate/USD/ZAR"

        return httpx.Response(
            status_code=200,
            request=httpx.Request("GET", url),
            json={"rate": 17.50}
        )

    monkeypatch.setattr(currency.httpx, "get", mock_get)

    rate = currency.get_exchange_rate(" usd ", "zar")

    assert isinstance(rate, Decimal)
    assert rate == Decimal("17.50")


def test_currency_conversion(monkeypatch):
    monkeypatch.setattr(
        currency,
        "get_exchange_rate",
        lambda base, target: Decimal("17.4749")
    )

    result = currency.convert_currency(
        Decimal("50.00"), "USD", "ZAR"
    )

    assert result == Decimal("873.75")


def test_network_error(monkeypatch):
    def mock_get(url, timeout):
        raise httpx.ConnectError("Connection failed")

    monkeypatch.setattr(currency.httpx, "get", mock_get)

    with pytest.raises(RuntimeError, match="Unable to connect"):
        currency.get_exchange_rate("USD", "ZAR")


def test_http_error(monkeypatch):
    def mock_get(url, timeout):
        return httpx.Response(
            status_code=500,
            request=httpx.Request("GET", url)
        )

    monkeypatch.setattr(currency.httpx, "get", mock_get)

    with pytest.raises(RuntimeError, match="unsuccessful response"):
        currency.get_exchange_rate("USD", "ZAR")


def test_missing_exchange_rate(monkeypatch):
    def mock_get(url, timeout):
        return httpx.Response(
            status_code=200,
            request=httpx.Request("GET", url),
            json={}
        )

    monkeypatch.setattr(currency.httpx, "get", mock_get)

    with pytest.raises(RuntimeError, match="Invalid response"):
        currency.get_exchange_rate("USD", "ZAR")

def test_currency_normalization():
    assert currency.get_exchange_rate(" zar ", "ZAR") == Decimal("1.0")
    