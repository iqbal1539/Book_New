from repository.book_repository import BookRepository
from schema import BookCreate, BookUpdate,BookResponse
from model.book import Book

class BookService:
    def __init__(self):
        self.repository = BookRepository()

    def get_book(self):
        books = self.repository.get_book()
        book_response = []
        for book in books:
            book_response.append(BookResponse.model_validate(book))
        return book_response

    def add_book(self, book_create: BookCreate):
        model=Book(**book_create.model_dump())
        db_obj=self.repository.add_book(model)
        return BookResponse.model_validate(db_obj)

    def update_book(self, isbn:str, book_update: BookUpdate):
        data=book_update.model_dump(exclude_unset=True,exclude_none=True)
        db_obj=self.repository.update_book(isbn, data)
        return BookResponse.model_validate(db_obj)

    def delete_book(self, isbn:str):
        db_obj=self.repository.delete_book(isbn)
        return BookResponse.model_validate(db_obj)

    def get_book_by_isbn(self, isbn:str):
        db_obj=self.repository.get_book_by_isbn(isbn)
        if db_obj:
            return BookResponse.model_validate(db_obj)
        return None