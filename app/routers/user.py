from fastapi import APIRouter, Body, FastAPI, Response, status, HTTPException, Depends
from ..schemas import UserCreate, User
from typing import List

from .. import models
from sqlalchemy.orm import Session
from ..database import get_db
from .. import utils

router = APIRouter(
    prefix="/users",
    tags=["users"]

)


# Get all the users
@router.get("", response_model=List[User])
def get_users(db: Session =Depends(get_db)):
    users = db.query(models.User).all()
    if not users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No users found")
    return users

# Get a specific user by ID
@router.get("/{id}", response_model=User)
def get_user_by_id(id: int, db: Session =Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id: {id} not found")
    return user

       


# Create a new user
@router.post("", status_code=status.HTTP_201_CREATED, response_model=User)
def create_user(user: UserCreate, db: Session =Depends(get_db)):

    # Hash the password before storing it
    hashed_password = utils.hash_passowrd(user.password)
    user.password = hashed_password


    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    if not new_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to create user")
    return new_user

# Update a user by ID
@router.put("/{id}")
def update_user(id: int, db: Session =Depends(get_db), user: UserCreate = Body(...)):
    user_to_update = db.query(models.User).filter(models.User.id == id).first()
    if user_to_update:
        user_to_update.email = user.email
        user_to_update.username = user.username
        user_to_update.password = user.password
        
        db.commit()
        db.refresh(user_to_update)

        return user_to_update
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id: {id} not found")