from models import Employee

Employees = [
    Employee(id=1, name="John Doe", description="Software Engineer", Role="Developer", salary=60000.0),
    Employee(id=2, name="Jane Smith", description="Project Manager", Role="Manager", salary=80000.0),
    Employee(id=3, name="Alice Johnson", description="Data Analyst", Role="Analyst", salary=70000.0),
    Employee(id=4, name="Bob Brown", description="UX Designer", Role="Designer", salary=65000.0)
]

def get_all():
    return Employees

def find_index(id: int):
    for index, employee in enumerate(Employees):
        if employee.id == id:
            return index
    return None

def get(index: int):
    return Employees[index]

def add(employee: Employee):
    Employees.append(employee)

def replace(index: int, employee: Employee):
    Employees[index] = employee

def remove(index: int):
    return Employees.pop(index)
