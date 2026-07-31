from fastapi import HTTPException

from sqlalchemy.orm import Session

from app import models
from app import schemas


def create_post(
    post: schemas.PostCreate,
    db: Session,
    current_user
):

    new_post = models.Post(
        title=post.title,
        content=post.content,
        user_id=current_user.id
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post



def get_all_posts(
    db: Session
):

    posts = db.query(
        models.Post
    ).all()

    return posts



def get_single_post(
    post_id: int,
    db: Session
):

    post = db.query(
        models.Post
    ).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post



def update_post(
    post_id: int,
    updated_post: schemas.PostUpdate,
    db: Session,
    current_user
):

    post = db.query(
        models.Post
    ).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    if (
        post.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    post.title = updated_post.title
    post.content = updated_post.content

    db.commit()
    db.refresh(post)

    return post



def delete_post(
    post_id: int,
    db: Session,
    current_user
):

    post = db.query(
        models.Post
    ).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    if (
        post.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    db.delete(post)
    db.commit()

    return {
        "message": "Post deleted"
    }