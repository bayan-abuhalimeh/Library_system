
from typing import List
from sqlalchemy.orm import Session
from infrastructure.database import SessionLocal
from domain.entities.book import Book, BookLibrary, bookUpdate
from fastapi import HTTPException, Depends, APIRouter
import datetime
from uuid import UUID
from domain.entities.member import Member

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/books/", response_model=List[BookLibrary])
def get_books(db: Session = Depends(get_db)):
    return db.query(Book).order_by(Book.book_id).all()

@router.get("/books/{book_id}", response_model=BookLibrary)
def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
    book = db.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@router.post("/books/", response_model=BookLibrary)
def create_book(book: BookLibrary, db: Session = Depends(get_db)):
    if not book.is_borrowed:
        book.borrowed_date = None
        book.borrowed_by = None
    db_book = Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@router.put("/books/{book_id}", response_model=BookLibrary)
def update_book(book_id: int, updated_book: bookUpdate, db: Session = Depends(get_db)):
    db_book = db.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    for key, value in updated_book.dict(exclude_unset=True).items():
        setattr(db_book, key, value)
    db.commit() 
    db.refresh(db_book)
    return db_book

@router.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.get(Book, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_book)
    db.commit()
    return {"message": "Book deleted successfully"}

@router.post("/borrow/{book_id}/{member_id}", response_model=BookLibrary)
def borrow_book(book_id: int, member_id: UUID, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.book_id == book_id).first()
    
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    if db_book.is_borrowed:
        raise HTTPException(status_code=409, detail="Book already borrowed")
    
    db_member = db.query(Member).filter(Member.member_id == member_id).first()
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    
    db_book.is_borrowed = True
    db_book.borrowed_by = member_id
    db_book.borrowed_date = datetime.utcnow()

    db.commit()
    db.refresh(db_book)

    return BookLibrary.from_orm(db_book)

@router.post("/return/{book_id}", response_model=BookLibrary)
def return_borrowed_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.book_id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    if not db_book.is_borrowed:
        raise HTTPException(status_code=400, detail="Book is not borrowed")

    borrowed_info = {
        "borrowed_by": db_book.borrowed_by,
        "borrowed_date": db_book.borrowed_date
    }

    db_book.is_borrowed = False
    db_book.borrowed_by = None
    db_book.borrowed_date = None

    db.commit()

    response = BookLibrary.from_orm(db_book)
    response.borrowed_by = borrowed_info["borrowed_by"]
    response.borrowed_date = borrowed_info["borrowed_date"]

    return response
