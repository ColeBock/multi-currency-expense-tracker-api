from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import app
from app.routers import expenses


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DATABASE_PATH", tmp_path / "test_expenses.db")

    monkeypatch.setattr(
        expenses, "get_exchange_rate", lambda base, target: Decimal("17.50")
    )

    with TestClient(app) as test_client:
        yield test_client


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {"message": "Welcome to the Expense Tracker API"}


def test_create_expense(client):
    response = client.post(
        "/expenses",
        json={
            "description": "Online course",
            "amount": "50.00",
            "currency": "USD",
            "category": "Education",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] > 0
    assert data["description"] == "Online course"
    assert Decimal(data["amount"]) == Decimal("50.00")
    assert Decimal(data["exchange_rate"]) == Decimal("17.50")
    assert Decimal(data["amount_zar"]) == Decimal("875.00")


def create_test_expense(client):
    response = client.post(
        "/expenses",
        json={
            "description": "Online course",
            "amount": "50.00",
            "currency": "USD",
            "category": "Education",
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def test_get_all_expenses(client):
    create_test_expense(client)

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_expense_by_id(client):
    expense_id = create_test_expense(client)

    response = client.get(f"/expenses/{expense_id}")

    assert response.status_code == 200
    assert response.json()["id"] == expense_id
    assert response.json()["description"] == "Online course"


def test_update_expense(client):
    expense_id = create_test_expense(client)

    response = client.put(
        f"/expenses/{expense_id}",
        json={
            "description": "Updated online course",
            "amount": "100.00",
            "currency": "USD",
            "category": "Education",
        },
    )

    assert response.status_code == 200
    assert Decimal(response.json()["amount"]) == Decimal("100.00")
    assert Decimal(response.json()["amount_zar"]) == Decimal("1750.00")

    saved_expense = client.get(f"/expenses/{expense_id}")

    assert saved_expense.status_code == 200
    assert saved_expense.json()["description"] == "Updated online course"


def test_delete_expense(client):
    expense_id = create_test_expense(client)

    response = client.delete(f"/expenses/{expense_id}")

    assert response.status_code == 204

    response = client.get(f"/expenses/{expense_id}")

    assert response.status_code == 404


def test_expense_not_found(client):
    response = client.get("/expenses/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Expense not found"


def test_invalid_expense(client):
    response = client.post(
        "/expenses",
        json={
            "description": "Online course",
            "amount": "-50.00",
            "currency": "XYZ",
            "category": "Education",
        },
    )

    assert response.status_code == 422

    response = client.get("/expenses")

    assert response.status_code == 200
    assert response.json() == []
