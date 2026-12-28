import logging

from fastapi import HTTPException

from models import Employee

logger = logging.getLogger(__name__)

Employees = [
    Employee(id=1, name="John Doe", description="Software Engineer", Role="Developer", salary=60000.0),
    Employee(id=2, name="Jane Smith", description="Project Manager", Role="Manager", salary=80000.0),
    Employee(id=3, name="Alice Johnson", description="Data Analyst", Role="Analyst", salary=70000.0),
    Employee(id=4, name="Bob Brown", description="UX Designer", Role="Designer", salary=65000.0)
]

def find_index(id: int):
    for index, employee in enumerate(Employees):
        if employee.id == id:
            return index
    logger.warning("Employee %s not found", id)
    raise HTTPException(status_code=404, detail="Employee not found")
