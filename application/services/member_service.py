from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from domain.entities.member import Member, membersData, membersUpdate

class MemberService:
    """
    Handles all business logic and persistence operations for the Member entity.
    """

    @staticmethod
    def get_all_members(db: Session) -> List[Member]:
        """Retrieves all members from the database."""
        return db.query(Member).order_by(Member.member_id).all()

    @staticmethod
    def get_member_by_id(db: Session, member_id: UUID) -> Optional[Member]:
        """Retrieves a single member by their ID."""
        return db.get(Member, member_id)

    @staticmethod
    def add_member(db: Session, member_data: membersData) -> Member:
        """Creates a new member and saves them to the database."""
        # Business logic: Any default values or format enforcement goes here
        
        db_member = Member(**member_data.dict())
        db.add(db_member)
        db.commit()
        db.refresh(db_member)
        return db_member

    @staticmethod
    def update_member(db: Session, member_id: UUID, updated_member: membersUpdate) -> Optional[Member]:
        """Updates an existing member. Returns None if member is not found."""
        db_member = MemberService.get_member_by_id(db, member_id)
        if not db_member:
            return None
        
        for key, value in updated_member.dict(exclude_unset=True).items():
            setattr(db_member, key, value)
            
        db.commit()
        db.refresh(db_member)
        return db_member

    @staticmethod
    def delete_member(db: Session, member_id: UUID) -> bool:
        """Deletes a member by their ID. Returns True if deleted, False otherwise."""
        db_member = MemberService.get_member_by_id(db, member_id)
        if not db_member:
            return False
        
        # Business logic: Ensure the member has no outstanding loans or fines before deletion
        # This check is crucial business logic that belongs here.
        # (Assuming you would add a check against loans/fines)
        
        db.delete(db_member)
        db.commit()
        return True
