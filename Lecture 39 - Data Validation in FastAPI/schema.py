from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional, List
from enum import Enum
from datetime import date


class UserRole(str, Enum):
    STUDENT = "student"
    TEACHER = "teacher"
    ADMIN = "admin"


class UserPermissionRequest(BaseModel):
    name: str

# class UserCreateRequest(BaseModel):
#     name: str
#     age: int | None = None
#     email: Optional[str] = None
#     password: str
#     courses: List[str] = []
#     role: UserRole = UserRole.STUDENT

class UserCreateRequest(BaseModel):
    user_id: int = Field(alias = "userId")
    name: str = Field(min_length=2, max_length=30)
    age: int = Field(gt=1, le=120)
    email: str = Field(
        pattern=r"^[^@]+@[^@]+\.[^@]+$",
        examples=['john@example.com']
    )
    password: str
    courses: List[str] = []
    role: UserRole = UserRole.STUDENT
    permission: list[UserPermissionRequest]
    start_date: date 
    end_date: date

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.lower()
    

    @model_validator(mode="after")
    def check_date(self):
        if self.start_date > self.end_date:
            raise ValueError("Start Date can't be after End Date")
        
        return self


class UserCreateResponse(BaseModel):
    name: str
    age: int | None = None