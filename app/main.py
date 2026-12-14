from contextlib import asynccontextmanager
from decimal import Decimal

from fastapi import FastAPI, HTTPException

from app.database import init_db
from app.routers.expenses import router as expenses_router
from app.services.currency import convert_currency, get_exchange_rate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("Database initialised successfully")
    yield


app = FastAPI(
    title="Multi-Currency Expense Tracker API",
    version="1.0.0",
    description=(
        "A REST API for managing expenses in multiple currencies, "
        "with automatic conversion to ZAR using external exchange rates "
        "and persistent SQLite storage."
    ),
    lifespan=lifespan
)

app.include_router(expenses_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Welcome to the Expense Tracker API"}


@app.get("/exchange-rates/{base_currency}/{target_currency}")
def exchange_rate(base_currency: str, target_currency: str) -> dict[str, str | Decimal]:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    try:
        rate = get_exchange_rate(base_currency, target_currency)
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    return {
        "base_currency": base_currency,
        "target_currency": target_currency,
        "exchange_rate": rate,
    }


@app.get("/convert")
def convert(
    amount: Decimal, base_currency: str, target_currency: str
) -> dict[str, str | Decimal]:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()

    try:
        converted_amount = convert_currency(amount, base_currency, target_currency)
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    return {
        "amount": amount,
        "base_currency": base_currency,
        "target_currency": target_currency,
        "converted_amount": converted_amount,
    }
