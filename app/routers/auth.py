from fastapi import APIRouter, Body, FastAPI, Response, status, HTTPException, Depends
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..schemas import UserPublic, AuthResponse
from typing import List
from sqlalchemy.orm import Session
from .. import database, schemas, models, utils, oauth2

router = APIRouter(
    prefix="/login",
    tags=["authentication"]
)

# login endpoint
@router.post("", status_code=status.HTTP_200_OK, response_model=AuthResponse)
def login(user: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    # Here you would typically verify the user's credentials
    # For simplicity, we will just return the user data

    # user will have username and password attributes

    existing_user = db.query(models.User).filter(models.User.email == user.username).first() 


    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if not utils.verify_password(user.password, existing_user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")
    
    # Generate a token (this is just a placeholder, implement your token generation logic)
    token = oauth2.create_access_token(data={"user_id": existing_user.id})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": existing_user
    }
    