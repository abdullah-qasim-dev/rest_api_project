from fastapi import FastAPI

from app.database import Base, engine
from app import models

from app.routers import auth, posts, comments, users

from fastapi.exceptions import RequestValidationError

from starlette.exceptions import HTTPException as StarletteHTTPException

from app.exception_handlers import (
    http_exception_handler,
    validation_exception_handler
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project 2 REST API")

app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(users.router)

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)


@app.get("/")
def home():

    return {
        "message": "API is running"
    }