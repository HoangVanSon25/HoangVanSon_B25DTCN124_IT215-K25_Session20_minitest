from pydantic import BaseModel
from typing import Optional

class ClassBase(BaseModel):
    id: int
    class_code: str
    class_name: str
    class Config:
        from_attributes = True