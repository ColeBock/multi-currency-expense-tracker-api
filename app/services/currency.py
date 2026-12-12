import httpx

url = "https://api.frankfurter.dev/v2/rate/USD/ZAR"

response = httpx.get(url, timeout=10.0)

print(response.status_code)
print(response.text)