from decimal import ROUND_HALF_UP, Decimal

import httpx


def get_exchange_rate(base_currency: str, target_currency: str) -> Decimal:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()
    
    if base_currency == target_currency:
        return Decimal('1.0')
    
    url = f"https://api.frankfurter.dev/v2/rate/{base_currency}/{target_currency}"

    try:
        response = httpx.get(url, timeout=10.0)
        response.raise_for_status()
        data = response.json(parse_float=Decimal)
        exchange_rate = Decimal(data["rate"])
        return exchange_rate
    
    except httpx.RequestError as error:
        raise RuntimeError("Unable to connect to currency API") from error

    except httpx.HTTPStatusError as error:
        raise RuntimeError("Currency API returned an unsuccessful response") from error 

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError("Invalid response from currency API") from error

def convert_currency(amount: Decimal, base_currency: str, target_currency: str) -> Decimal:
    exchange_rate = get_exchange_rate(base_currency, target_currency)
    converted_amount = amount * exchange_rate
    rounded_amount = converted_amount.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    ) 
    return rounded_amount





def main() -> None:
    # print(f'USD to ZAR: {get_exchange_rate("USD", "ZAR")}')
    # print(f'EUR to ZAR: {get_exchange_rate("EUR", "ZAR")}')
    # print(f'GBP to ZAR: {get_exchange_rate("GBP", "ZAR")}')

    # print(get_exchange_rate("ZAR", "ZAR"))
    # print(get_exchange_rate("usd", "zar"))
    # print(get_exchange_rate(" USD ", " ZAR "))
    # print(get_exchange_rate(" zar ", "ZAR"))

    # rate = get_exchange_rate("USD", "ZAR")
    # print(rate)
    # print(type(rate))

    print(convert_currency(Decimal("50.00"), "USD", "ZAR"))
    print(convert_currency(Decimal("100.00"), "EUR", "ZAR"))
    print(convert_currency(Decimal("75.50"), "GBP", "ZAR"))
    print(convert_currency(Decimal("250.00"), "ZAR", "ZAR"))
    print(convert_currency(Decimal("0.00"), "USD", "ZAR"))

if __name__ == "__main__":
    main()




