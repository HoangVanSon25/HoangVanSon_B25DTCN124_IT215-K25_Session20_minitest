from pydantic import BaseModel, Field
from typing import Optional, Any
from schemas.class_schema import ClassBase
class StudentBase(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=1)

class StudentCreate(StudentBase):
    class_id: int = Field(..., ge=1)


class StudentResponse(StudentBase):
    id: int
    classroom: ClassBase
    class Config:
        from_attributes = True

def create_response_get_all(statusCode: int, message: str, path: str, data: Optional[Any] = None, error: Optional[str] = None):
    return {
        "statusCode": statusCode,
        "message": message,
        "path": path,
        "data": data,
        "error": error
    }