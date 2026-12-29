# Employee Management API

A small FastAPI backend to list, search, create, update and delete employees.

## Problem
Employee details need to be managed in one place, with bad data rejected and clear errors returned.

## User roles
| Role | Can do |
|---|---|
| HR admin | Create, update and delete employees |
| Manager | List, search and view employees |

These are the intended users. **Roles are not enforced yet**: there is no login.

## Core entity: Employee
| Field | Type | Rule |
|---|---|---|
| id | integer | greater than 0, unique |
| name | text | 2 to 50 characters |
| description | text | required, up to 200 characters |
| Role | text | job role, 2 to 30 characters |
| salary | number | greater than 0 |

Spaces at the start and end of text are removed before the rules are checked.

## Business rules
- Two employees cannot have the same id.
- When updating, the id in the URL and in the body must match.
- Only an existing employee can be viewed, updated or deleted.

## API contract
| Method and URL | Request body | Success | Errors |
|---|---|---|---|
| GET /Employees?name= | none | 200, list of employees | none |
| GET /Employees/{id} | none | 200, employee | 404, 422 |
| POST /Employees | employee | 201, created employee | 409, 422 |
| PUT /Employees/{id} | employee | 200, updated employee | 400, 404, 422 |
| DELETE /Employees/{id} | none | 200, deleted employee | 404, 422 |

`name` is optional. It matches part of a name and ignores capital or small letters.

Employee (request and response):
```json
{"id": 10, "name": "Ravi", "description": "Backend", "Role": "Developer", "salary": 50000}
```

### Errors
| Code | Meaning |
|---|---|
| 400 | id in URL and body do not match |
| 404 | employee not found |
| 409 | id already exists |
| 422 | invalid data |

Errors 400, 404 and 409 look like this:
```json
{"detail": "Employee not found"}
```
For 422, `detail` is a list that shows which field is wrong and why.

## Files
| File | Job |
|---|---|
| main.py | route layer: API endpoints and logging setup |
| service.py | service layer: business rules, errors and search |
| repository.py | repository layer: reads and changes the employee list |
| models.py | Employee model and validation |
| test_main.py | tests for normal, invalid and failure cases |

## Run
```powershell
python -m venv myvenv
myvenv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```
Interactive API docs: http://127.0.0.1:8000/docs

## Test
```powershell
pytest test_main.py -v
```

## Limitations
- Data is kept in memory and is lost when the server restarts.
- There is no login or permission check.
- The service layer raises HTTP errors directly, so it is still tied to FastAPI.
- Settings are not yet read from environment variables.
