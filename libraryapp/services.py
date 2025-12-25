from fastapi import HTTPException
from . import models, repositories

author_repo = repositories.AuthorRepository()
book_repo = repositories.BookRepository()

class AuthorService:
    def create_author(self, db, data):
        return author_repo.create(db, models.Author(**data.dict()))

    def get_author(self, db, author_id):
        author = author_repo.get(db, author_id)
        if not author:
            raise HTTPException(404, "Author not found")
        return author
    
    def list_authors(self, db):
        return author_repo.list(db)

    def update_author(self, db, author_id, data):
        author = author_repo.get(db, author_id)
        if not author:
            raise HTTPException(404, "Author not found")
        return author_repo.update(db, author, data.dict(exclude_unset=True))

    def delete_author(self, db, author_id):
        author = author_repo.get(db, author_id)
        if not author:
            raise HTTPException(404, "Author not found")
        author_repo.delete(db, author)


class BookService:
    def create_book(self, db, data):
        author = author_repo.get(db, data.author_id)
        if not author:
            raise HTTPException(400, "Invalid author_id")

        book = models.Book(**data.dict())
        return book_repo.create(db, book)

    def get_book(self, db, book_id):
        book = book_repo.get(db, book_id)
        if not book:
            raise HTTPException(404, "Book not found")
        return book
    
    def list_books(self, db, skip: int, limit: int):
        return book_repo.list(db, skip, limit)

    def update_book(self, db, book_id, data):
        book = book_repo.get(db, book_id)
        if not book:
            raise HTTPException(404, "Book not found")
        return book_repo.update(db, book, data.dict(exclude_unset=True))

    def delete_book(self, db, book_id):
        book = book_repo.get(db, book_id)
        if not book:
            raise HTTPException(404, "Book not found")
        book_repo.delete(db, book)
    



