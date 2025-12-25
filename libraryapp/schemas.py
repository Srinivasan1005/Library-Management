from datetime import date
from pydantic import BaseModel,Field

class AuthorBase(BaseModel):
    name: str = Field(..., min_length=3,max_length=50)
    bio: str | None = None

class AuthorCreate(AuthorBase):
    pass

class AuthorResponse(AuthorBase):
    id: int
    class Config:
        orm_mode = True


class AuthorUpdate(BaseModel):
    name: str | None = None
    bio: str | None = None


class BookBase(BaseModel):
    title: str
    isbn: str
    published_date: date
    author_id: int

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int
    author: AuthorResponse
    class Config:
        orm_mode = True


class BookUpdate(BaseModel):
    title: str | None = None
    isbn: str | None = None
    published_date: date | None = None
    author_id: int | None = None





