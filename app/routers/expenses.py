from decimal import Decimal, ROUND_HALF_UP

from fastapi import APIRouter, HTTPException

from app.database import insert_expense
from app.schemas import ExpenseCreate, ExpenseResponse
from app.services.currency import get_exchange_rate


router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post("", status_code=201)
def create_expense(expense: ExpenseCreate) -> ExpenseResponse:
    try:
        exchange_rate = get_exchange_rate(expense.currency, "ZAR")
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    converted_amount = expense.amount * exchange_rate

    amount_zar = converted_amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    amount_cents = int(expense.amount * 100)
    amount_zar_cents = int(amount_zar * 100)

    expense_id = insert_expense(
        description=expense.description,
        amount=amount_cents,
        currency=expense.currency,
        exchange_rate=str(exchange_rate),
        amount_zar=amount_zar_cents,
        category=expense.category,
    )

    return ExpenseResponse(
        id=expense_id,
        description=expense.description,
        amount=expense.amount,
        currency=expense.currency,
        exchange_rate=exchange_rate,
        amount_zar=amount_zar,
        category=expense.category,
    )
