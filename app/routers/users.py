from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app import schemas

from app.security import get_current_user

from app.services import user_service


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get(
    "/",
    response_model=list[schemas.UserList]
)
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return user_service.get_all_users(
        db,
        current_user
    )


@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return user_service.delete_user(
        user_id,
        db,
        current_user
    )