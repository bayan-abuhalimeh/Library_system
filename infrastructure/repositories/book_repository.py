from sqlalchemy.orm import Session
from domain.entities.book import Book

class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Book).order_by(Book.book_id).all()

    def get_by_id(self, book_id: int):
        return self.db.get(Book, book_id)

    def create(self, book: Book):
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def update(self, book: Book):
        self.db.commit()
        self.db.refresh(book)
        return book

    def delete(self, book: Book):
        self.db.delete(book)
        self.db.commit()





# from typing import List
# from sqlalchemy.orm import Session
# from database import SessionLocal
# from domain.entities.books import Book, BookLibrary, bookUpdate
# from fastapi import HTTPException, Depends, APIRouter
# import datetime
# from uuid import UUID


# from domain.entities.members import Member

# router = APIRouter(prefix="/books", tags=["Books"])

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.get("/books/", response_model=List[BookLibrary])
# def get_books(db: Session = Depends(get_db)):
#     return db.query(Book).order_by(Book.book_id).all()

# @router.get("/books/{book_id}", response_model=BookLibrary)
# def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
#     book = db.get(Book, book_id)
#     if not book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     return book

# @router.post("/books/", response_model=BookLibrary)
# def create_book(book: BookLibrary, db: Session = Depends(get_db)):
#     db_book = Book(**book.dict())
#     db.add(db_book)
#     db.commit()
#     db.refresh(db_book)
#     return db_book

# @router.put("/books/{book_id}", response_model=BookLibrary)
# def update_book(book_id: int, updated_book: bookUpdate, db: Session = Depends(get_db)):
#     db_book = db.get(Book, book_id)
#     if not db_book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     for key, value in updated_book.dict(exclude_unset=True).items():
#         setattr(db_book, key, value)
#     db.commit() 
#     db.refresh(db_book)
#     return db_book

# @router.delete("/books/{book_id}")
# def delete_book(book_id: int, db: Session = Depends(get_db)):
#     db_book = db.get(Book, book_id)
#     if not db_book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     db.delete(db_book)
#     db.commit()
#     return {"message": "Book deleted successfully"}

# @router.post("/borrow/{book_id}/{member_id}", response_model=BookLibrary)
# def borrow_book(book_id: int, member_id: UUID, db: Session = Depends(get_db)):
#     db_book = db.get(Book, book_id)
    
#     if not db_book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     if db_book.is_borrowed:
#         raise HTTPException(status_code=400, detail="Book already borrowed")
#     db_member = db.get(Member, member_id)
#     if not db_member:
#         raise HTTPException(status_code=404, detail="Member not found")
    
#     db_book.is_borrowed = True
#     db_book.borrowed_by = member_id
#     db_book.borrowed_date = datetime.utcnow()
#     db.commit()
#     db.refresh(db_book)
#     return db_book

# @router.post("/return/{book_id}", response_model=BookLibrary)
# def return_borrowed_book(book_id: int, db: Session = Depends(get_db)):
#     db_book = db.get(Book, book_id)
#     if not db_book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     if not db_book.is_borrowed:
#         raise HTTPException(status_code=400, detail="Book is not borrowed")
    
#     borrowed_info = {
#         "borrowed_by" : db_book.borrowed_by,
#         "borrowed_date" : db_book.borrowed_date
#     }

#     db_book.is_borrowed = False
#     db_book.borrowed_by = None
#     db_book.borrowed_date = None

#     db_book.is_borrowed = False
#     db_book.borrowed_by = None
#     db_book.borrowed_date = None
#     db.commit()
#     db.refresh(db_book)
#     return db_book

