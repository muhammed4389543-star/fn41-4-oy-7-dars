from pydantic import BaseModel
from typing import List, Optional
from app.schemas.employee import EmployeeResponse

class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(BaseModel):
    name: Optional[str] = None

class DepartmentResponse(DepartmentBase):
    id: int
    employees: List[EmployeeResponse] = []

    class Config:
        from_attributes = True