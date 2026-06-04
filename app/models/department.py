from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base
from typing import List

class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True,nullable=False)

    employees: Mapped[List["Employee"]] = relationship( #type: ignore
        "Employee", 
        back_populates="department", 
        cascade="all, delete-orphan"
    )