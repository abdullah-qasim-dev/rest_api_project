from fastapi import FastAPI

from app.database import Base, engine
from app import models

from app.routers import auth, posts, comments

Base.metadata.create_all(
    bind=engine
)


app = FastAPI(title="Project 2 REST API")


app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(comments.router)


@app.get("/")
def home():

    return {
        "message": "API is running"
    }