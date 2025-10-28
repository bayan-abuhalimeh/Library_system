from sqlalchemy.orm import Session
from uuid import UUID
from datetime import datetime
from domain.entities.book import Book
from domain.entities.member import Member
from .book_service import BookService
from .member_service import MemberService

class LibraryService:
    """
    Handles cross-entity transactions like borrowing and returning books.
    These operations require logic from both Book and Member domains.
    """

    @staticmethod
    def borrow_book(db: Session, book_id: int, member_id: UUID) -> Book:
        """
        Processes the borrowing transaction.
        Contains critical business rules for both entities.
        """
        # 1. Look up Book (using BookService for data retrieval)
        db_book = BookService.get_book_by_id(db, book_id)
        if not db_book:
            raise ValueError("Book not found")

        # 2. Book Business Rules
        if db_book.is_borrowed:
            raise ValueError("Book already borrowed")

        # 3. Look up Member (using MemberService for data retrieval)
        db_member = MemberService.get_member_by_id(db, member_id)
        if not db_member:
            raise ValueError("Member not found")
        
        # 4. Member Business Rules (e.g., check borrowing limit, check member status)
        # We would add specific checks here, e.g.:
        # if db_member.loan_count >= 5: raise ValueError("Member reached loan limit")

        # 5. Execute Transaction
        db_book.is_borrowed = True
        db_book.borrowed_by = member_id
        db_book.borrowed_date = datetime.utcnow()
        
        db.commit()
        db.refresh(db_book)
        return db_book

    @staticmethod
    def return_book(db: Session, book_id: int) -> Book:
        """
        Processes the return transaction.
        """
        db_book = BookService.get_book_by_id(db, book_id)
        if not db_book:
            raise ValueError("Book not found")

        # Book Business Rules
        if not db_book.is_borrowed:
            raise ValueError("Book is not currently borrowed")
        
        # Business Logic: Calculate fines based on borrowed_date and today's date
        # (A separate FineService could be called here)

        # Execute Transaction
        db_book.is_borrowed = False
        db_book.borrowed_by = None
        db_book.borrowed_date = None
        
        db.commit()
        db.refresh(db_book)
        return db_book
