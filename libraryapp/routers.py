from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import schemas, services

router = APIRouter()
author_service = services.AuthorService()
book_service = services.BookService()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
#AUTHOR API
#CREATE THE AUTHOR DETAILS:
@router.post("/authors", response_model=schemas.AuthorResponse, tags=["Authors"])
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    return author_service.create_author(db, author)

#GET THE AUTHOR DETAILS NO PAGE 
@router.get("/authors", response_model=list[schemas.AuthorResponse], tags=["Authors"])
def list_authors(db: Session = Depends(get_db)):
    return author_service.list_authors(db)

# GET THE PERTICULAR
@router.get("/authors/{author_id}", response_model=schemas.AuthorResponse, tags=["Authors"])
def get_author(author_id: int, db: Session = Depends(get_db)):
    return author_service.get_author(db, author_id)

# UPDATE THE AUTHOR DEATAILS
@router.put("/authors/{author_id}", response_model=schemas.AuthorResponse, tags=["Authors"])
def update_author(author_id: int, author: schemas.AuthorUpdate, db: Session = Depends(get_db)):
    return author_service.update_author(db, author_id, author)

# DEL THE PERTICULAR RECORD 
@router.delete("/authors/{author_id}", status_code=204, tags=["Authors"])
def delete_author(author_id: int, db: Session = Depends(get_db)):
    author_service.delete_author(db, author_id)

#BOOK API 
#FOR CREATE THE BOOK
@router.post("/books", response_model=schemas.BookResponse, tags=["Books"])
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return book_service.create_book(db, book)

#LIST THE ALL BOOKS WITH PAGINATION
@router.get("/books", response_model=list[schemas.BookResponse], tags=["Books"])
def list_books(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return book_service.list_books(db, skip, limit)


#GET THE PERTICULAR DETAILS OF THE BOOK
@router.get("/books/{book_id}", response_model=schemas.BookResponse, tags=["Books"])
def get_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.get_book(db, book_id)

#UPDATE THE DETAILS
@router.put("/books/{book_id}", response_model=schemas.BookResponse, tags=["Books"])
def update_book(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    return book_service.update_book(db, book_id, book)

#DEL THE BOOK RECORD
@router.delete("/books/{book_id}", status_code=204, tags=["Books"])
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book_service.delete_book(db, book_id)