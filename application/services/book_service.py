from sqlalchemy.orm import Session
from typing import List, Optional
from domain.entities.book import Book, BookLibrary, bookUpdate

class BookService:
    """
    Handles all business logic and persistence operations for the Book entity.
    """

    @staticmethod
    def get_all_books(db: Session) -> List[Book]:
        """Retrieves all books from the database."""
        # Note: Sorting logic moved here from the router
        return db.query(Book).order_by(Book.book_id).all()

    @staticmethod
    def get_book_by_id(db: Session, book_id: int) -> Optional[Book]:
        """Retrieves a single book by its ID."""
        # Using db.get() is efficient for primary key lookup
        return db.get(Book, book_id)

    @staticmethod
    def create_book(db: Session, book_data: BookLibrary) -> Book:
        """Creates a new book and saves it to the database."""
        # Business logic: Any pre-save validation or data manipulation goes here
        
        db_book = Book(**book_data.dict())
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
        return db_book

    @staticmethod
    def update_book(db: Session, book_id: int, updated_book: bookUpdate) -> Optional[Book]:
        """Updates an existing book. Returns None if book is not found."""
        db_book = BookService.get_book_by_id(db, book_id)
        if not db_book:
            return None
        
        # Logic for updating attributes
        for key, value in updated_book.dict(exclude_unset=True).items():
            setattr(db_book, key, value)
            
        db.commit()
        db.refresh(db_book)
        return db_book

    @staticmethod
    def delete_book(db: Session, book_id: int) -> bool:
        """Deletes a book by its ID. Returns True if deleted, False otherwise."""
        db_book = BookService.get_book_by_id(db, book_id)
        if not db_book:
            return False
        
        # Business logic: Check for dependencies before deleting (e.g., is it currently borrowed?)
        # For simplicity, we rely on the LoanService to handle borrowing status.
        if db_book.is_borrowed:
            raise ValueError("Cannot delete a book that is currently borrowed.")

        db.delete(db_book)
        db.commit()
        return True
