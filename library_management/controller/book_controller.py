from fastapi import APIRouter, status
from schema import BookCreate, BookResponse
from service.book_service import BookService
router = APIRouter(prefix="/books")

@router.get("", status_code=status.HTTP_200_OK)
def get_all_books():
    service = BookService()
    return service.get_all_books()

@router.post("", status_code=status.HTTP_201_CREATED)
def add_book(book_payload: BookCreate):
    service = BookService()
    return service.add_book(book_payload)


@router.patch("/borrow/{book_id}", status_code=status.HTTP_200_OK)
def borrow_book(book_id: int):
    service = BookService()
    return service.borrow_book(book_id)

@router.patch("/return/{book_id}", status_code=status.HTTP_200_OK)
def return_book_by_id(book_id: int):
    service = BookService()
    return service.return_book(book_id)

@router.get("/{book_id}", status_code=status.HTTP_200_OK)
def get_book_by_id(book_id: int):
    service = BookService()
    return service.get_book_by_id(book_id)

@router.delete("/{book_id}", status_code=status.HTTP_200_OK)
def delete_book_by_id(book_id: int):
    service = BookService()
    return service.delete_book(book_id)