from pydantic import BaseModel, ConfigDict, Field

class Employee(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)  # "   " becomes ""

    id: int = Field(gt=0)
    name: str = Field(min_length=2, max_length=50)
    description: str = Field(max_length=200)
    Role: str = Field(min_length=2, max_length=30)
    salary: float = Field(gt=0)