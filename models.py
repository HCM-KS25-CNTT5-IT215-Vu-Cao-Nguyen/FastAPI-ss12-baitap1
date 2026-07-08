from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key = True, index = True)
    fullName: Mapped[int] = mapped_column(nullable = False)
    email: Mapped[str] = mapped_column(String(255),unique = False, nullable = False)