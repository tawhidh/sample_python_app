from sqlalchemy import Column, String, Integer
from app.db import Base


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True,
                        index=True, autoincrement=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    grade = Column(String, nullable=False)
