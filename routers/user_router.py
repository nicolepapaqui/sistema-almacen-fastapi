from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from database import get_session
from models.user import User
from controllers import user_controller
from database_test import users_db


router = APIRouter(prefix = "/users",
                 tags = ["users"])

@router.get("/")
async def users(db: Session = Depends(get_session)):
    return user_controller.get_all_users(db)

@router.get("/{id}")
async def search_user(id: int):
    users = list(filter(lambda user: user.id == id, users_db))

    if not users:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return users

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(new_user: User, db: Session= Depends(get_session)):
    return user_controller.create_user(db, new_user)
# async def create_user(user : User):
#     if user in users_db:
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exist")
#     users_db.append(user)
#     return {"message" : "User created succesfully "}

@router.put("/")
async def user(user: User):
    return update_user(user)

def update_user(user: User):

    found = False

    for index, current_user in enumerate(users_db):
        if current_user.id == user.id:
            users_db[index] = user
            found = True

    if not found:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return {"message" : "User updated succesfully"}