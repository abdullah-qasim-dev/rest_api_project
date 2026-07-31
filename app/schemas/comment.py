from pydantic import BaseModel, ConfigDict

from .user import UserBasic
from .post import PostBasic


class CommentCreate(BaseModel):
    content: str


class CommentUpdate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    content: str

    user: UserBasic
    post: PostBasic

    model_config = ConfigDict(from_attributes=True)