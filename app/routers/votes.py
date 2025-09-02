from fastapi import APIRouter, Body, FastAPI, Response, status, HTTPException, Depends
from .. import models, oauth2, schemas
from sqlalchemy.orm import Session
from ..database import engine, get_db



router = APIRouter(
    prefix="/votes",
    tags=["votes"]
)

# Vote on a post
@router.post("", status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    # Check if the post exists
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id: {vote.post_id} does not exist")
    
    # Check if the user has already voted on this post
    vote_query = db.query(models.Votes).filter(models.Votes.post_id == vote.post_id, models.Votes.user_id == current_user.id).first()
   
    # For adding a vote
    if(vote.dir == 1):
        if vote_query:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"user {current_user.id} has already voted on post {vote.post_id}")
        # Add the vote
        new_vote = models.Votes(post_id=vote.post_id, user_id=current_user.id)
        db.add(new_vote)    
        db.commit()
        return {"message": "Vote added"}

    # For removing a vote
    else:
        # Check if the vote exists
        if not vote_query:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exist")
        
        # Remove the vote
        db.delete(vote_query)
        db.commit()
        return {"message": "Vote removed"}
