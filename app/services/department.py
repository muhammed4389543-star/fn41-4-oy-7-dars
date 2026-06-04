from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate

class DepartmentService:
    @staticmethod
    def get_all(db: Session):
        stmt = select(Department)
        return db.scalars(stmt).all()

    @staticmethod
    def get_by_id(db: Session, dep_id: int):
        stmt = select(Department).where(Department.id == dep_id)
        return db.scalars(stmt).first()

    @staticmethod
    def create(db: Session, schema: DepartmentCreate):
        db_dep = Department(name=schema.name)
        db.add(db_dep)
        db.commit()
        db.refresh(db_dep)
        return db_dep

    @staticmethod
    def update(db: Session, dep_id: int, schema: DepartmentUpdate):
        db_dep = DepartmentService.get_by_id(db, dep_id)
        if not db_dep:
            return None
        
        for key, value in schema.model_dump(exclude_unset=True).items():
            setattr(db_dep, key, value)
            
        db.commit()
        db.refresh(db_dep)
        return db_dep

    @staticmethod
    def delete(db: Session, dep_id: int):
        db_dep = DepartmentService.get_by_id(db, dep_id)
        if not db_dep:
            return None
        db.delete(db_dep)
        db.commit()
        return db_dep