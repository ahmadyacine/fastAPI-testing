from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime
from pydantic.types import conint
from typing import Annotated

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserCreate(UserBase):
    pass

class User(BaseModel):
    id: int
    email: EmailStr
    username: str
    created_at: datetime

    class Config:
        from_attributes = True
 
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Vote Schema
class Vote(BaseModel):
    post_id: int
    
    dir: Annotated[int, conint(le=1)]  # 1 for upvote, 0 for remove vote


# Post Schemas
class BasePost(BaseModel):
    title: str
    content: str
    published: bool = True
    category: Optional[str] = None
    rating: Optional[int] = None
    #owner_id: int

class PostCreate(BasePost):
    pass 

class Post(BaseModel):
    owner_id: int
    owner: User
    title: str
    content: str
    published: bool = True
    created_at: datetime

    
    class Config:
        from_attributes = True

class PostOut(BaseModel):
    Post: Post
    Votes: int

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None


class UserPublic(BaseModel):
    id: int
    username: str
    email: EmailStr
    class Config:
        from_attributes = True
    

class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic


