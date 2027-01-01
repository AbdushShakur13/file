
from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    status: str


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    status: str
    class Config:
        from_attributes =True

