import logging

from fastapi import FastAPI, HTTPException

from data import Employees, find_index
from models import Employee

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI()

@app.get("/")
def greet():
    return "Hello, welcome to the program!"

@app.get("/Employees/{id}")
def get_employee_by_id(id: int):
    return Employees[find_index(id)]

@app.get("/Employees")
def get_employee(name: str = ""):
    return [e for e in Employees if name.lower() in e.name.lower()]

@app.post("/Employees", status_code=201)
def create_employee(employee: Employee):
    if any(existing.id == employee.id for existing in Employees):
        logger.warning("Create rejected: id %s already exists", employee.id)
        raise HTTPException(status_code=409, detail="Employee id already exists")
    Employees.append(employee)
    logger.info("Employee %s created", employee.id)
    return employee

@app.put("/Employees/{id}")
def update_employee(id: int, updated_employee: Employee):
    if updated_employee.id != id:
        logger.warning("Update rejected: URL id %s, body id %s", id, updated_employee.id)
        raise HTTPException(status_code=400, detail="Id in URL and body must match")
    Employees[find_index(id)] = updated_employee
    logger.info("Employee %s updated", id)
    return updated_employee

@app.delete("/Employees/{id}")
def delete_employee(id: int):
    deleted_employee = Employees.pop(find_index(id))
    logger.info("Employee %s deleted", id)
    return deleted_employee