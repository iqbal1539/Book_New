from database import SessionLocal
from model.book import Book

class BookRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def get_book(self):
        return self.connection.query(Book).all()

    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.flush()
        self.connection.refresh(book)
        self.connection.commit()
        return book

    def update_book(self, isbn: str, data:dict):
        book=self.connection.query(Book).filter(Book.isbn==isbn).first()

        if book is None:
            return False

        for key,value in data.items():
            setattr(book,key,value)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def delete_book(self, isbn: str):
        book=self.connection.query(Book).filter(Book.isbn==isbn).first()
        if book is None:
            return False
        self.connection.delete(book)
        self.connection.commit()
        self.connection.refresh(book)
        return True

    def get_book_by_isbn(self, isbn: str):
        return self.connection.query(Book).filter(Book.isbn==isbn).first()
