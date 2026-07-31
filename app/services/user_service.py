from fastapi import HTTPException

from sqlalchemy.orm import Session

from app import models


def get_all_users(
    db: Session,
    current_user
):

    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin only"
        )

    users = db.query(
        models.User
    ).all()

    return users



def delete_user(
    user_id: int,
    db: Session,
    current_user
):

    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin only"
        )

    user = db.query(
        models.User
    ).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted"
    }