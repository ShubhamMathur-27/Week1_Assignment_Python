import logging

from fastapi import FastAPI

import service
from models import Employee

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

app = FastAPI()

@app.get("/")
def greet():
    return "Hello, welcome to the program!"

@app.get("/Employees/{id}")
def get_employee_by_id(id: int):
    return service.get_by_id(id)

@app.get("/Employees")
def get_employee(name: str = ""):
    return service.search(name)

@app.post("/Employees", status_code=201)
def create_employee(employee: Employee):
    return service.create(employee)

@app.put("/Employees/{id}")
def update_employee(id: int, updated_employee: Employee):
    return service.update(id, updated_employee)

@app.delete("/Employees/{id}")
def delete_employee(id: int):
    return service.delete(id)
