from sqlalchemy.orm import Session
from domain.entities.member import Member

class MemberRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Member).all()

    def get_by_id(self, member_id):
        return self.db.get(Member, member_id)

    def create(self, member: Member):
        self.db.add(member)
        self.db.commit()
        self.db.refresh(member)
        return member

    def update(self, member: Member):
        self.db.commit()
        self.db.refresh(member)
        return member

    def delete(self, member: Member):
        self.db.delete(member)
        self.db.commit()









# from typing import List
# from sqlalchemy.orm import Session
# from database import SessionLocal
# from entities.members import Member, membersData, membersUpdate
# from fastapi import Depends, HTTPException, APIRouter


# router = APIRouter(prefix="/members", tags=["Members"])

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.post("/members/", response_model=membersData)
# def add_member(members: membersData, db: Session = Depends(get_db)):
#     db_member = Member(**members.dict())
#     db.add(db_member)
#     db.commit()
#     db.refresh(db_member)
#     return db_member

# @router.get("/members/", response_model=List[membersData])
# def get_members(db: Session = Depends(get_db)):
#     return db.query(Member).order_by(Member.member_id).all()

# @router.get("/members/{member_id}", response_model=membersData)
# def get_member_by_id(member_id: int, db: Session = Depends(get_db)):
#     member = db.get(Member, member_id)
#     if not member:
#         raise HTTPException(status_code=404, detail="Member not found")
#     return member


# @router.put("/members/{member_id}", response_model=membersData)
# def update_member(member_id: int, updated_member: membersUpdate, db: Session = Depends(get_db)):
#     db_member = db.get(Member, member_id)
#     if not db_member:
#         raise HTTPException(status_code=404, detail="Member not found")
#     for key, value in updated_member.dict(exclude_unset=True).items():
#         setattr(db_member, key, value)
#     db.commit() 
#     db.refresh(db_member)
#     return db_member


# @router.delete("/members/{member_id}")
# def delete_member(member_id: int, db: Session = Depends(get_db)):
#     db_member = db.get(Member, member_id)
#     if not db_member:
#         raise HTTPException(status_code=404, detail="Member not found")
#     db.delete(db_member)
#     db.commit()
#     return {"message": "Member deleted successfully"}
