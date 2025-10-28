from typing import Optional
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from infrastructure.database import Base
from pydantic import BaseModel, field_validator, validator
from uuid import UUID as pyUUID

class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    is_borrowed = Column(Boolean, nullable=False, default=False)
    borrowed_date = Column(DateTime, nullable=True, default=None)
    borrowed_by = Column(UUID(as_uuid=True), ForeignKey("members.member_id"), nullable=True, default=None)
    borrower = relationship("Member", back_populates="borrowed_books")

# Pydantic models

class BookLibrary(BaseModel): #BookOut (read)
    book_id: int
    title: str
    author: str
    is_borrowed: bool = False
    borrowed_date: Optional[datetime] = None
    borrowed_by: Optional[pyUUID] = None

    @field_validator("borrowed_date", "borrowed_by")
    @classmethod
    def validate_borrowed_fields(cls, v, info):
        is_borrowed = info.data.get("is_borrowed", False)
        # If not borrowed, always clear the fields
        if not is_borrowed:
            return None
        # If borrowed, allow v to be None (route sets it right after)
        return v

class bookUpdate(BaseModel):
    title: Optional[str]
    author: Optional[str]
    is_borrowed: Optional[bool]
    borrowed_date: Optional[datetime]
    borrowed_by: Optional[pyUUID]