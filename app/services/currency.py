import httpx


def get_exchange_rate(base_currency: str, target_currency: str) -> float:
    base_currency = base_currency.strip().upper()
    target_currency = target_currency.strip().upper()
    
    if base_currency == target_currency:
        return 1.0
    
    url = f"https://api.frankfurter.dev/v2/rate/{base_currency}/{target_currency}"

    try:
        response = httpx.get(url, timeout=10.0)
        response.raise_for_status()
        data = response.json()
        exchange_rate = data["rate"]
        return exchange_rate
    
    except httpx.RequestError as error:
        raise RuntimeError("Unable to connect to currency API") from error

    except httpx.HTTPStatusError as error:
        raise RuntimeError("Currency API returned an unsuccessful response") from error 

    except (ValueError, KeyError, TypeError) as error:
        raise RuntimeError("Invalid response from currency API") from error


def main() -> None:
    print(f'USD to ZAR: {get_exchange_rate("USD", "ZAR")}')
    print(f'EUR to ZAR: {get_exchange_rate("EUR", "ZAR")}')
    print(f'GBP to ZAR: {get_exchange_rate("GBP", "ZAR")}')

    print(get_exchange_rate("ZAR", "ZAR"))
    print(get_exchange_rate("usd", "zar"))
    print(get_exchange_rate(" USD ", " ZAR "))
    print(get_exchange_rate(" zar ", "ZAR"))

if __name__ == "__main__":
    main()




