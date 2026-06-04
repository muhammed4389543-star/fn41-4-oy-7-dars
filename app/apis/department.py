from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from app.services.department import DepartmentService

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(schema: DepartmentCreate, db: Session = Depends(get_db)):
    return DepartmentService.create(db, schema)

@router.get("/", response_model=list[DepartmentResponse])
def get_all_departments(db: Session = Depends(get_db)):
    return DepartmentService.get_all(db)

@router.get("/{dep_id}", response_model=DepartmentResponse)
def get_department(dep_id: int, db: Session = Depends(get_db)):
    db_dep = DepartmentService.get_by_id(db, dep_id)
    if not db_dep:
        raise HTTPException(status_code=404, detail="Department topilmadi")
    return db_dep

@router.put("/{dep_id}", response_model=DepartmentResponse)
def update_department(dep_id: int, schema: DepartmentUpdate, db: Session = Depends(get_db)):
    db_dep = DepartmentService.update(db, dep_id, schema)
    if not db_dep:
        raise HTTPException(status_code=404, detail="Department topilmadi")
    return db_dep

@router.delete("/{dep_id}", status_code=204)
def delete_department(dep_id: int, db: Session = Depends(get_db)):
    db_dep = DepartmentService.delete(db, dep_id)
    if not db_dep:
        raise HTTPException(status_code=404, detail="Department topilmadi")
    return None