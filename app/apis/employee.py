from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.services.employee import EmployeeService
from app.services.department import DepartmentService

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(schema: EmployeeCreate, db: Session = Depends(get_db)):
    if not DepartmentService.get_by_id(db, schema.department_id):
        raise HTTPException(status_code=400, detail="Bunday Department mavjud emas")
    return EmployeeService.create(db, schema)

@router.get("/", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    return EmployeeService.get_all(db)

@router.get("/{emp_id}", response_model=EmployeeResponse)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    db_emp = EmployeeService.get_by_id(db, emp_id)
    if not db_emp:
        raise HTTPException(status_code=404, detail="Xodim topilmadi")
    return db_emp

@router.put("/{emp_id}", response_model=EmployeeResponse)
def update_employee(emp_id: int, schema: EmployeeUpdate, db: Session = Depends(get_db)):
    if schema.department_id and not DepartmentService.get_by_id(db, schema.department_id):
        raise HTTPException(status_code=400, detail="Bunday Department mavjud emas")
        
    db_emp = EmployeeService.update(db, emp_id, schema)
    if not db_emp:
        raise HTTPException(status_code=404, detail="Xodim topilmadi")
    return db_emp

@router.delete("/{emp_id}", status_code=204)
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    db_emp = EmployeeService.delete(db, emp_id)
    if not db_emp:
        raise HTTPException(status_code=404, detail="Xodim topilmadi")
    return None