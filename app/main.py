from fastapi import FastAPI

from decimal import Decimal

from app.services.currency import get_exchange_rate, convert_currency

app = FastAPI(
    title="Multi-Currency Expense Tracker API",
    version="1.0.0"
)


@app.get("/exchange-rates/{base_currency}/{target_currency}")
def exchange_rate(base_currency: str, target_currency: str) -> dict[str, str | Decimal]:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    rate = get_exchange_rate(base_currency, target_currency)

    return {
        "base_currency": base_currency,
        "target_currency": target_currency,
        "exchange_rate": rate
    }

@app.get("/convert")
def convert(amount: Decimal, base_currency: str, target_currency: str) -> dict[str, str | Decimal]:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()
    
    converted_amount = convert_currency(amount, base_currency, target_currency)
    
    return {
        "amount": amount,
        "base_currency": base_currency,
        "target_currency": target_currency,
        "converted_amount": converted_amount
    }