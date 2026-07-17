from sqlalchemy.orm import Session, joinedload
from models.students_model import Student

def get_all_students(db: Session):
    data = db.query(Student).options(joinedload(Student.classroom)).all()
    return data

def create_student(db: Session, student_data):
    new_student = Student(**student_data.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return db.query(Student).options(joinedload(Student.classroom)).filter(Student.id == new_student.id).first()