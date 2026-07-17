from fastapi import FastAPI
from database import Base, engine
from models.students_model import Student
from models.classrooms_model import Classroom
from routers import students_router

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(students_router.router)
