from repository.book_repository import BookRepository
from schema import BookCreate, BookResponse
from model.book_model import Book

class BookService:
    def __init__(self):
        self.book_repo = BookRepository()

    def add_book(self, book: BookCreate):
        model = Book(**book.model_dump())
        model.status = 'Available'
        db_object = self.book_repo.add_book(model)
        return BookResponse.model_validate(db_object)

    def get_all_books(self):
        books = self.book_repo.get_all_books()
        book_list = []
        for book in books:
            book_list.append(BookResponse.model_validate(book))
        return book_list
        # return [
        #     BookResponse.model_validate(book)
        #         for book in books
        # ]

    def get_book_by_id(self, book_id: int):
        db_object = self.book_repo.get_book(book_id)
        if db_object:
            return BookResponse.model_validate(db_object)
        else:
            return 'Book not found'

    def delete_book(self, book_id: int):
        self.book_repo.delete_book(book_id)

    def borrow_book(self, book_id: int):
        book = self.book_repo.get_book(book_id)
        if book and book.status == 'Available':
            print("Inside if block")
            book.status = 'Borrowed'
            book = self.book_repo.borrow_book(book)
            return BookResponse.model_validate(book)
        else:
            return 'Book not found'

    def return_book(self, book_id: int):
        book = self.book_repo.get_book(book_id)
        if book:
            book.status = 'Available'
            book = self.book_repo.return_book(book)
            return BookResponse.model_validate(book)
        else:
            return 'Book not found'

