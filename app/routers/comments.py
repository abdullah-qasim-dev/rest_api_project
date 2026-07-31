from fastapi import APIRouter, Depends, status

from sqlalchemy.orm import Session

from app.database import get_db

from app import schemas

from app.security import get_current_user

from app.services import comment_service


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


@router.post(
    "/{post_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=schemas.CommentResponse
)
def create_comment(
    post_id: int,
    comment: schemas.CommentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return comment_service.create_comment(
        post_id,
        comment,
        db,
        current_user
    )


@router.get(
    "/post/{post_id}",
    response_model=list[schemas.CommentResponse]
)
def get_comments(
    post_id: int,
    db: Session = Depends(get_db)
):

    return comment_service.get_comments(
        post_id,
        db
    )


@router.put(
    "/{comment_id}",
    response_model=schemas.CommentResponse
)
def update_comment(
    comment_id: int,
    updated_comment: schemas.CommentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return comment_service.update_comment(
        comment_id,
        updated_comment,
        db,
        current_user
    )


@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return comment_service.delete_comment(
        comment_id,
        db,
        current_user
    )