from sqlmodel import Session, select
from database import get_session

from models.user import User

def get_all_users(db : Session):
    return db.exec(select(User)).all()

def search_user(db: Session, id: int):
    query = select(User).where(User.id == id)
    return db.exec(query).all()

def create_user(db: Session, new_user: User):
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def update_user(db: Session, user: User):
    #TO DO
    return
    
