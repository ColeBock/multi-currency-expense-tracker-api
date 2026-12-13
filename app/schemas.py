from decimal import Decimal

from pydantic import BaseModel, Field, field_validator


class ExpenseCreate(BaseModel):
    description: str = Field(min_length=1, max_length=200)
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    currency: str = Field(min_length=3, max_length=3)
    category: str = Field(min_length=1, max_length=50)


    @field_validator("currency", mode="before")
    @classmethod
    def validate_currency(cls, value: object) -> str:
        if not isinstance(value, str):
            raise ValueError("Currency must be a string")

        value = value.strip().upper()
        supported_currencies = {"USD", "EUR", "GBP", "ZAR"}

        if value not in supported_currencies:
            raise ValueError("Unsupported currency")

        return value


    @field_validator("description", "category", mode="before")
    @classmethod
    def validate_text(cls, value: object) -> str:
        if not isinstance(value, str):
            raise ValueError("Value must be a string")

        value = value.strip()

        if not value:
            raise ValueError("Value cannot be empty")

        return value

class ExpenseResponse(ExpenseCreate):
    id: int
    exchange_rate: Decimal
    amount_zar: Decimal