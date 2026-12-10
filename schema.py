from pydantic import BaseModel
from typing import Optional
class BookCreate(BaseModel):
    title: str
    isbn: str
    category: str
    quantity: int
class BookResponse(BookCreate):
    id: int
    class Config:
        from_attributes = True

class BookUpdate(BaseModel):
    title: Optional[str]
    author: Optional[str]
    category: Optional[str]
    quantity: Optional[int]