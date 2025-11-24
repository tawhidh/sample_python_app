from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str
    age: int
    grade: str


class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    grade: str | None = None


class StudentResponse(BaseModel):
    student_id: int
    name: str
    age: int
    grade: str

    class Config:
        orm_mode = True
