from pydantic import BaseModel, ConfigDict

from .user import UserBasic


class PostCreate(BaseModel):
    title: str
    content: str


class PostUpdate(BaseModel):
    title: str
    content: str


class PostBasic(BaseModel):
    id: int
    title: str

    model_config = ConfigDict(from_attributes=True)


class PostResponse(BaseModel):
    id: int
    title: str
    content: str

    user: UserBasic

    model_config = ConfigDict(from_attributes=True)