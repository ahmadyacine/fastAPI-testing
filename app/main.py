
from fastapi import  FastAPI
from . import models
from .database import engine
from .routers import auth, post, user, votes
from fastapi.middleware.cors import CORSMiddleware
from ..config import settings

# Create the database tables
# models.Base.metadata.create_all(bind=engine)



app = FastAPI()


# Allow your local frontend origins here
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    "http://localhost:8000",
    "https://www.google.com"
    # or "*" in learning/dev only
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # or ["*"] for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)





app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(votes.router)

@app.get("/")
async def root():
    return {"message": "Hello, World!"}

