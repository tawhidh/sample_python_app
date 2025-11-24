from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student_schema import StudentCreate, StudentUpdate


class StudentService:

    def create(self, db: Session, student_data: StudentCreate):
        new_student = Student(
            name=student_data.name,
            age=student_data.age,
            grade=student_data.grade
        )
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student

    def get(self, db: Session, student_id: str):
        return db.query(Student).filter(Student.student_id == student_id).first()

    def list(self, db: Session):
        return db.query(Student).all()

    def update(self, db: Session, student_id: str, data: StudentUpdate):
        student = self.get(db, student_id)
        if not student:
            return None

        if data.name is not None:
            student.name = data.name
        if data.age is not None:
            student.age = data.age
        if data.grade is not None:
            student.grade = data.grade

        db.commit()
        db.refresh(student)
        return student

    def delete(self, db: Session, student_id: str):
        student = self.get(db, student_id)
        if not student:
            return False

        db.delete(student)
        db.commit()
        return True
