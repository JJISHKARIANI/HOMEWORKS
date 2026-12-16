from pydantic import BaseModel, ConfigDict 
from typing import Optional

class BookSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)


    id: int
    title: str
    author: str
    is_available: Optional[bool] = None 
    pages: int


class BookResponseSchema(BaseModel):
    book: list[BookSchema]  


    