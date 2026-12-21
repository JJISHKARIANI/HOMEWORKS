from pydantic import BaseModel,  Field, ConfigDict
from typing import Optional


class MovieSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str = Field(max_length=50)
    director: str = Field(max_length=50)
    release_year: Optional[int] = None
    duration_minutes: int 
    is_deleted: bool = False

class MovieCreate(BaseModel):

    title: str = Field(max_length=50)
    director: str = Field(max_length=50)
    release_year: Optional[int] = None
    duration_minutes: int 

class MovieUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=50)
    director: Optional[str] = Field(default=None, max_length=50)
    release_year: Optional[int] = None      
    duration_minutes: Optional[int] = None


class MovieResponseSchema(BaseModel):
    movies: list[MovieSchema]