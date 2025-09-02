from fastapi import APIRouter, Body, FastAPI, Response, status, HTTPException, Depends
from sqlalchemy import func
from ..schemas import BasePost, PostCreate, Post, PostOut
from typing import List, Optional
from .. import models, oauth2
from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)

# Get all posts
@router.get("", response_model=List[PostOut])
def get_post(db: Session =Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit:int = 10, search: Optional[str] = ""):
    # cursor.execute("""
    #     SELECT * FROM posts
    #                """)
    # posts = cursor.fetchall()

    # i want to get only the posts of the current user
    # and also implement limit and search functionality
    #posts = db.query(models.Post).filter(models.Post.owner_id == current_user.id).all()
    
    posts = db.query(models.Post, func.count(models.Votes.post_id).label("Votes")).join(models.Votes, models.Votes.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).all()

    if posts:
        return posts
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No posts found")


# Get a specific post by ID
@router.get("/{id}", response_model=PostOut)
def get_post_by_id(id: int, db: Session =Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""
    # SELECT * FROM posts WHERE post_id = %s;
    # """, (str(id),))

    # post = cursor.fetchone()
    # if post: 
    #     return {"data": post}
    # else:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")
    #post = db.query(models.Post).filter(models.Post.id == id).first()

    #post =db.query(models.Post, func.count(models.Votes.post_id).label("Votes")).join(models.Votes, models.Votes.post_id == models.Post.id, isouter=True).group_by(models.Post.id).first()
    
    post_with_votes = (
        db.query(models.Post, func.count(models.Votes.post_id).label("Votes"))
        .join(models.Votes, models.Votes.post_id == models.Post.id, isouter=True)
        .group_by(models.Post.id)
        .filter(models.Post.id == id)
        .first()
    )

    if not post_with_votes:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")
    
    post, votes = post_with_votes  # Unpack the tuple
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    
    return  {"Post": post, "Votes": votes}


# Create a new post
@router.post("", status_code = status.HTTP_201_CREATED, response_model=Post)
def create_post(post: PostCreate, db: Session =Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""
    #     INSERT INTO posts (title, content, rating, published, category)
    #     VALUES (%s, %s, %s, %s, %s) RETURNING *;
    # """, (post.title, post.content, post.rating, post.published, post.category))
    # new_post = cursor.fetchone()
    # conn.commit()
    
    # what does **post.dict() do?
    # It converts the Pydantic model to a dictionary, allowing us to pass the data directly to the SQLAlchemy model.
    # {'title': 'Mddddbrmj', 'content': 'Mbrmj is the best platform', 'published': True, 'category': None, 'rating': None}
    # will pass the data as keyword arguments to the Post model
    # This is useful for creating a new instance of the Post model with the provided data.
    # How it will look inside models.Post:
    # Post(title='Mddddbrmj', content='Mbrmj is the best platform, published=True, category=None, rating=None)
    print(current_user)
    new_post = models.Post(
      owner_id=current_user.id,  **post.dict()  # Use the Post model to create a new post
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    if not new_post:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to create post")

    return  new_post

  


# Delete a post by ID
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(id: int, db: Session =Depends(get_db) , current_user: int = Depends(oauth2.get_current_user)):

    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")

    # Check if the current user is the owner of the post
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    # Delete the post
    db.query(models.Post).filter(models.Post.id == id).delete(synchronize_session=False)
    # Commit the changes to the database
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
    # cursor.execute("""
    # SELECT * FROM posts WHERE post_id = %s;
    # """, (str(id),))
    # post = cursor.fetchone()

    # if post:
    #     cursor.execute("""        
    #                    DELETE FROM posts WHERE post_id = %s;
    #     """, (str(id),))
    #     conn.commit()

    #     return Response(status_code=status.HTTP_204_NO_CONTENT)
    # else:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")
    
# Update a post by ID
@router.put("/{id}", response_model=Post)
def update_post(id: int, post: PostCreate, db: Session =Depends(get_db) , current_user: int = Depends(oauth2.get_current_user)):

    post_to_update = db.query(models.Post).filter(models.Post.id == id).first()
    # print(post_to_update)
    if post_to_update:
        post_to_update.title = post.title
        post_to_update.content = post.content
        post_to_update.rating = post.rating
        post_to_update.published = post.published
        post_to_update.category = post.category
        
        db.commit()
        db.refresh(post_to_update)

        return  post_to_update
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")


    # cursor.execute("""
    # SELECT * FROM posts WHERE post_id = %s;
    # """, (str(id),))
    # post_to_update = cursor.fetchone()

    # if post_to_update:
    #     cursor.execute("""
    #     UPDATE posts
    #     SET title = %s, content = %s, rating = %s, published = %s, category = %s
    #     WHERE post_id = %s RETURNING *;""", (post.title, post.content, post.rating, post.published, post.category, str(id)))
    #     conn.commit()
    #     post_data = cursor.fetchone()

    #     return {"message": "Post updated successfully", "post_data": post_data}
    
    # else:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {id} not found")
    