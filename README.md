# Multi-Currency Expense Tracker API

A RESTful backend application for managing multi-currency expenses and converting foreign transactions into South African rand (ZAR) using external exchange-rate data.

## Overview

This project was developed to gain practical experience in Python backend development, REST API design, external API integration, relational databases and automated testing.

The application allows users to create, retrieve, update and delete expenses while preserving exchange rates and converted monetary amounts.

## Features

- Full CRUD operations for expense management
- Exchange-rate integration with the Frankfurter API
- Automatic currency conversion into ZAR
- Support for USD, EUR, GBP and ZAR expense records
- Persistent storage using SQLite
- Input validation using Pydantic
- Decimal-based monetary calculations
- Parameterised SQL queries
- HTTP exception handling
- Interactive Swagger API documentation
- 14 automated tests using Pytest

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| SQLite | Relational database |
| HTTPX | External API communication |
| Pydantic | Data validation |
| Decimal | Monetary precision |
| Pytest | Automated testing |
| Git and GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[Client / Swagger UI] --> B[FastAPI]
    B --> C[Pydantic Validation]
    C --> D[Expense Router]
    D --> E[Currency Service]
    E --> F[Frankfurter API]
    D --> G[Database Layer]
    G --> H[(SQLite)]
```

The application separates API routing, validation, currency conversion and database operations into independent modules to improve maintainability.

## Project Structure

```text
multi-currency-expense-tracker-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── expenses.py
│   └── services/
│       ├── __init__.py
│       └── currency.py
├── tests/
│   ├── test_expenses.py
│   └── test_currency.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ColeBock/multi-currency-expense-tracker-api.git
cd multi-currency-expense-tracker-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python -m uvicorn app.main:app --reload
```

The SQLite database is automatically initialised during application startup.

## API Documentation

Once the application is running, access the interactive API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/exchange-rates/{base_currency}/{target_currency}` | Retrieve an exchange rate |
| GET | `/convert` | Convert a monetary amount |
| POST | `/expenses` | Create an expense |
| GET | `/expenses` | Retrieve all expenses |
| GET | `/expenses/{expense_id}` | Retrieve a specific expense |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

## Example Request

POST `/expenses`

```json
{
    "description": "Online course",
    "amount": "50.00",
    "currency": "USD",
    "category": "Education"
}
```

Example response — HTTP 201 Created:

```json
{
    "id": 1,
    "description": "Online course",
    "amount": "50.00",
    "currency": "USD",
    "category": "Education",
    "exchange_rate": "17.50",
    "amount_zar": "875.00"
}
```

The exchange rate shown is illustrative. Actual rates depend on the external API response.

## Database Design

The expenses table stores the original monetary amount, currency, exchange rate, converted ZAR amount, category and creation timestamp.

Monetary amounts are stored as integer minor units, and exchange rates are stored as decimal strings to minimise floating-point precision issues.

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The initial test suite contains 14 passing tests covering:

- Expense CRUD operations
- Currency conversion
- Input validation
- Missing expenses
- Network failures
- HTTP errors
- Unexpected API responses

Tests use isolated temporary databases and simulated external API responses.

## Current Limitations

- Designed as a local, single-user portfolio MVP.
- No authentication or user authorisation.
- Expense records support four currencies.
- Currency calculations use two decimal places.
- Some external API failures return a general HTTP 502 response.
- A test-client dependency deprecation warning remains outstanding.

## Future Development

- User authentication and authorisation
- Expense filtering and pagination
- Monthly spending reports
- Exchange-rate caching
- Improved error handling and API documentation
- PostgreSQL integration
- Docker containerisation
- GitHub Actions CI/CD
- Cloud deployment
- Frontend expense dashboard

## Author

Cole Bock

GitHub: https://github.com/ColeBock