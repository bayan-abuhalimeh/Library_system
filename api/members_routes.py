
from typing import List
from sqlalchemy.orm import Session
from infrastructure.database import SessionLocal
from domain.entities.member import Member, MemberCreate, membersData, membersUpdate
from fastapi import Depends, HTTPException, APIRouter
from uuid import UUID as pyUUID

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/members/", response_model=membersData)
def add_member(members: MemberCreate, db: Session = Depends(get_db)):
    db_member = Member(**members.dict())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member

@router.get("/members/", response_model=List[membersData])
def get_members(db: Session = Depends(get_db)):
    members= db.query(Member).order_by(Member.member_id).all()
    for member in members:
        member.borrowed_books = [b for b in member.borrowed_books if b.is_borrowed]
    return members

@router.get("/members/{member_id}", response_model=membersData)
def get_member_by_id(member_id: pyUUID, db: Session = Depends(get_db)):
    member = db.get(Member, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member


@router.put("/members/{member_id}", response_model=membersData)
def update_member(member_id: pyUUID, updated_member: membersUpdate, db: Session = Depends(get_db)):
    db_member = db.get(Member, member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    for key, value in updated_member.dict(exclude_unset=True).items():
        setattr(db_member, key, value)
    db.commit() 
    db.refresh(db_member)
    return db_member


@router.delete("/members/{member_id}")
def delete_member(member_id: pyUUID, db: Session = Depends(get_db)):
    db_member = db.get(Member, member_id)
    if not db_member:
        raise HTTPException(status_code=404, detail="Member not found")
    db.delete(db_member)
    db.commit()
    return {"message": "Member deleted successfully"}
