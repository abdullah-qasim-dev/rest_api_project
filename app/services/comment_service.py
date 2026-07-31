from fastapi import HTTPException

from sqlalchemy.orm import Session

from app import models
from app import schemas


def create_comment(
    post_id: int,
    comment: schemas.CommentCreate,
    db: Session,
    current_user
):

    post = db.query(
        models.Post    # 
    ).filter(
        models.Post.id == post_id
    ).first()


    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    new_comment = models.Comment(
        content=comment.content,
        user_id=current_user.id,
        post_id=post_id
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment



def get_comments(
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

    comments = db.query(
        models.Comment
    ).filter(
        models.Comment.post_id == post_id
    ).all()

    return comments



def update_comment(
    comment_id: int,
    updated_comment: schemas.CommentUpdate,
    db: Session,
    current_user
):

    comment = db.query(
        models.Comment
    ).filter(
        models.Comment.id == comment_id
    ).first()

    if not comment:
        raise HTTPException(
            status_code=404,
            detail="Comment not found"
        )

    if (
        comment.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    comment.content = updated_comment.content

    db.commit()
    db.refresh(comment)

    return comment



def delete_comment(
    comment_id: int,
    db: Session,
    current_user
):

    comment = db.query(
        models.Comment
    ).filter(
        models.Comment.id == comment_id
    ).first()

    if not comment:
        raise HTTPException(
            status_code=404,
            detail="Comment not found"
        )

    if (
        comment.user_id != current_user.id
        and current_user.role != "admin"
    ):
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    db.delete(comment)
    db.commit()

    return {
        "message": "Comment deleted"
    }