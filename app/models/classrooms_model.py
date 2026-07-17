from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class Classroom(Base):
    __tablename__ = "classrooms"
    id = Column(Integer, primary_key=True, index=True)
    class_code = Column(String(255), nullable=False)
    class_name = Column(String(255), nullable=False)
    students = relationship("Student", back_populates="classroom")