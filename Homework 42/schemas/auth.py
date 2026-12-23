from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional

class UserCreateSchema(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserResponseSchema(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class UserUpdateSchema(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=40)
    email: Optional[EmailStr] =  Field(default=None,  max_length=70)
    is_active: Optional[bool] = None




