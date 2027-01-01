from database import SessionLocal
from model.book_model import Book

class BookRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def get_all_books(self):
        return self.connection.query(Book).all()

    def get_book(self, book_id: int):
        return self.connection.query(Book).filter(Book.id == book_id).scalar()

    def delete_book(self, book_id: int):
        book = self.connection.query(Book).filter(Book.id == book_id).scalar()
        if book:
            self.connection.delete(book)
            self.connection.commit()
            return "Deleted Book Successfully"
        else:
            return "Book not found"

    def borrow_book(self, book: Book):
        self.connection.merge(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def return_book(self, book : Book):
        self.connection.merge(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book



