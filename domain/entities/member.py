from typing import Optional, List
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from domain.entities.book import BookLibrary
from infrastructure.database import Base
from pydantic import BaseModel
import uuid
from uuid import UUID as pyUUID

class Member(Base):
    __tablename__ = "members"
    member_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)

    borrowed_books = relationship("Book", back_populates="borrower")

# Pydantic models
class membersData(BaseModel):
    member_id: pyUUID
    name: str
    email: str
    borrowed_books: Optional[List[BookLibrary]] = []

    class Config:
        from_attributes = True

class membersUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None 

class MemberCreate(BaseModel):
    name: str
    email: str