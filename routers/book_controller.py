from fastapi import APIRouter,status
from schema import BookCreate,BookUpdate,BookResponse
from service.book_service import BookService

router = APIRouter(prefix="/book",tags=["book"])
@router.get("/book")
def get_book():
    service = BookService()
    return service.get_book()

@router.post("/book",status_code=status.HTTP_201_CREATED)
def add_book(book:BookCreate):
    service = BookService()
    return service.add_book(book)

@router.patch("/book/{isbn}",status_code=status.HTTP_200_OK)
def update_book(isbn:str,book:BookUpdate):
    service = BookService()
    return service.update_book(isbn,book)
@router.delete("/book/{isbn}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(isbn:str):
    service = BookService()
    return service.delete_book(isbn)

@router.get("/book/{isbn}",status_code=status.HTTP_200_OK)
def get_book_by_isbn(isbn:str):
    service = BookService()
    return service.get_book_by_isbn(isbn)

