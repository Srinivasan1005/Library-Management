from sqlalchemy.orm import Session
from . import models

class AuthorRepository:
    def create(self, db: Session, author):
        db.add(author)
        db.commit()
        db.refresh(author)
        return author

    def get(self, db: Session, author_id: int):
        return db.query(models.Author).filter_by(id=author_id).first()

    def list(self, db: Session):
        return db.query(models.Author).all()

    def update(self, db: Session, author, data: dict):
        for key, value in data.items():
            setattr(author, key, value)
        db.commit()
        db.refresh(author)
        return author
    
    def delete(self, db: Session, author):
        db.delete(author)
        db.commit()


class BookRepository:
    
    def create(self, db: Session, book):
        db.add(book)
        db.commit()
        db.refresh(book)
        return book

    def get(self, db: Session, book_id: int):
        return db.query(models.Book).filter_by(id=book_id).first()

    def list(self, db, skip: int = 0, limit: int = 10):
        return (
            db.query(models.Book)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def update(self, db: Session, book, data: dict):
        for key, value in data.items():
            setattr(book, key, value)
        db.commit()
        db.refresh(book)
        return book
    
    def delete(self, db: Session, book):
        db.delete(book)
        db.commit()
    
