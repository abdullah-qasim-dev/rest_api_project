from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.database import get_db
from app import models, schemas
from app.security import (
    hash_password,
    verify_password,
    create_access_token
)


router = APIRouter(prefix="/auth",tags=["Auth"])


@router.post("/register",status_code=status.HTTP_201_CREATED,response_model=schemas.UserResponse)

def register(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(
        models.User
    ).filter(
        models.User.email == user.email
    ).first()


    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    normalized_role =user.role.strip().lower()
    if normalized_role not in ["user", "admin"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid role. Must be 'user' or 'admin'"
        )


    hashed_password = hash_password(
        user.password
    )


    new_user = models.User(
        name=user.name,
        email=user.email,
        hashed_password=hashed_password,
        role=normalized_role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    return new_user



@router.post(
    "/login",
    response_model=schemas.Token
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    db_user = db.query(
        models.User
    ).filter(
        models.User.email == form_data.username
    ).first()


    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )


    if not verify_password(
        form_data.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )


    token = create_access_token(
        {
            "sub": str(db_user.id),
            "role": db_user.role
        }
    )


    return {
        "access_token": token,
        "token_type": "bearer"
    }