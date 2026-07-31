from fastapi import APIRouter, Depends, status

from sqlalchemy.orm import Session

from app.database import get_db

from app import schemas

from app.security import get_current_user

from app.services import post_service


router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=schemas.PostResponse
)
def create_post(
    post: schemas.PostCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return post_service.create_post(
        post,
        db,
        current_user
    )


@router.get(
    "/",
    response_model=list[schemas.PostResponse]
)
def get_posts(
    db: Session = Depends(get_db)
):

    return post_service.get_all_posts(
        db
    )


@router.get(
    "/{post_id}",
    response_model=schemas.PostResponse
)
def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):

    return post_service.get_single_post(
        post_id,
        db
    )


@router.put(
    "/{post_id}",
    response_model=schemas.PostResponse
)
def update_post(
    post_id: int,
    updated_post: schemas.PostUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return post_service.update_post(
        post_id,
        updated_post,
        db,
        current_user
    )


@router.delete("/{post_id}")
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return post_service.delete_post(
        post_id,
        db,
        current_user
    )