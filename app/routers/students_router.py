from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated
from services.students_service import get_all_students, create_student
from schemas.student_schema import create_response_get_all, StudentCreate
from models.classrooms_model import Classroom
from models.students_model import Student

depends_db = Annotated[Session, Depends(get_db)]
router = APIRouter()

@router.get("/students")
def get_student(db: depends_db, request: Request):
    data = get_all_students(db)
    return create_response_get_all(
        statusCode=200,
        message="Lấy danh sách sinh viên thành công!",
        path=request.url.path,
        data=data
    )

@router.post("/students", status_code=201)
def add_student(student: StudentCreate, db: depends_db, request: Request):
    classroom = db.query(Classroom).filter(Classroom.id == student.class_id).first()
    if not classroom:
        return JSONResponse(
            status_code=404,
            content=create_response_get_all(
                statusCode=404,
                message="Không tìm thấy lớp học!",
                path=request.url.path,
                data=None,
                error="ERR-CLASS-01"
            )
        )
    
    existing_student = db.query(Student).filter(Student.student_code == student.student_code).first()
    if existing_student:
        return JSONResponse(
            status_code=400,
            content=create_response_get_all(
                statusCode=400,
                message="Mã sinh viên đã tồn tại!",
                path=request.url.path,
                data=None,
                error="ERR-STUDENT-01"
            )
        )

    data = create_student(db, student)
    return create_response_get_all(
        statusCode=201,
        message="Thêm mới sinh viên thành công!",
        path=request.url.path,
        data=data
    )
