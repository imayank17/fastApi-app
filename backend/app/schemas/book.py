from typing import Optional
from pydantic import BaseModel, ConfigDict


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    price: float
    stock: int
    publication_year: int


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    genre: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    publication_year: Optional[int] = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    price: float
    stock: int
    publication_year: int

    model_config = ConfigDict(from_attributes=True)