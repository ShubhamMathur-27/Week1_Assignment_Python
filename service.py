import logging

from fastapi import HTTPException

import repository
from models import Employee

logger = logging.getLogger(__name__)

def require_index(id: int):
    index = repository.find_index(id)
    if index is None:
        logger.warning("Employee %s not found", id)
        raise HTTPException(status_code=404, detail="Employee not found")
    return index

def search(name: str):
    return [e for e in repository.get_all() if name.lower() in e.name.lower()]

def get_by_id(id: int):
    return repository.get(require_index(id))

def create(employee: Employee):
    if repository.find_index(employee.id) is not None:
        logger.warning("Create rejected: id %s already exists", employee.id)
        raise HTTPException(status_code=409, detail="Employee id already exists")
    repository.add(employee)
    logger.info("Employee %s created", employee.id)
    return employee

def update(id: int, employee: Employee):
    if employee.id != id:
        logger.warning("Update rejected: URL id %s, body id %s", id, employee.id)
        raise HTTPException(status_code=400, detail="Id in URL and body must match")
    repository.replace(require_index(id), employee)
    logger.info("Employee %s updated", id)
    return employee

def delete(id: int):
    deleted = repository.remove(require_index(id))
    logger.info("Employee %s deleted", id)
    return deleted
