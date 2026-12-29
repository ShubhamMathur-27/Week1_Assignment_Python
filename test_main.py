import pytest
from fastapi.testclient import TestClient

from repository import Employees
from main import app

client = TestClient(app)
NEW = {"id": 10, "name": "Ravi", "description": "Backend", "Role": "Developer", "salary": 50000}

@pytest.fixture(autouse=True)
def reset_data():
    original = list(Employees)
    yield                      # the test runs here
    Employees[:] = original    # put the list back for the next test

# Normal cases
def test_list_employees():
    assert len(client.get("/Employees").json()) == 4

def test_search_by_name():
    names = [e["name"] for e in client.get("/Employees?name=JOHN").json()]
    assert names == ["John Doe", "Alice Johnson"]

def test_create_update_delete():
    assert client.post("/Employees", json=NEW).status_code == 201
    assert client.put("/Employees/10", json={**NEW, "salary": 60000}).json()["salary"] == 60000
    assert client.delete("/Employees/10").status_code == 200
    assert client.get("/Employees/10").status_code == 404

# Invalid cases
def test_negative_salary_is_rejected():
    assert client.post("/Employees", json={**NEW, "salary": -1}).status_code == 422

def test_blank_name_is_rejected():
    assert client.post("/Employees", json={**NEW, "name": "   "}).status_code == 422

# Failure cases
def test_employee_not_found():
    assert client.get("/Employees/99").status_code == 404

def test_duplicate_id():
    assert client.post("/Employees", json={**NEW, "id": 1}).status_code == 409

def test_id_mismatch():
    assert client.put("/Employees/1", json=NEW).status_code == 400
