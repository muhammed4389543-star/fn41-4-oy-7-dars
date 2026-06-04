from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

class EmployeeService:
    @staticmethod
    def get_all(db: Session):
        stmt = select(Employee)
        return db.scalars(stmt).all()

    @staticmethod
    def get_by_id(db: Session, emp_id: int):
        stmt = select(Employee).where(Employee.id == emp_id)
        return db.scalars(stmt).first()

    @staticmethod
    def create(db: Session, schema: EmployeeCreate):
        db_emp = Employee(**schema.model_dump())
        db.add(db_emp)
        db.commit()
        db.refresh(db_emp)
        return db_emp

    @staticmethod
    def update(db: Session, emp_id: int, schema: EmployeeUpdate):
        db_emp = EmployeeService.get_by_id(db, emp_id)
        if not db_emp:
            return None
        
        for key, value in schema.model_dump(exclude_unset=True).items():
            setattr(db_emp, key, value)
            
        db.commit()
        db.refresh(db_emp)
        return db_emp

    @staticmethod
    def delete(db: Session, emp_id: int):
        db_emp = EmployeeService.get_by_id(db, emp_id)
        if not db_emp:
            return None
        db.delete(db_emp)
        db.commit()
        return db_emp