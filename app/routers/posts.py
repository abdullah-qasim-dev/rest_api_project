from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.security import get_current_user


router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)


# CREATE
@router.post("/", status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def create_post(
    post: schemas.PostCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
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



# GET ALL POSTS
@router.get("/",response_model=list[schemas.PostResponse])
def get_posts(
    db: Session = Depends(get_db)
):

    posts = db.query(
        models.Post
    ).all()

    return posts



# GET SINGLE POST
@router.get("/{post_id}",response_model=schemas.PostResponse)
def get_post(
    post_id: int,
    db: Session = Depends(get_db)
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



# UPDATE POST (OWNER ONLY)
@router.put(
    "/{post_id}",
    response_model=schemas.PostResponse
)
def update_post(
    post_id: int,
    updated_post: schemas.PostUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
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


    if (post.user_id != current_user.id and current_user.role != "admin"):
        raise HTTPException(
        status_code=403,
        detail="Not allowed"
        )

    post.title = updated_post.title
    post.content = updated_post.content


    db.commit()
    db.refresh(post)


    return post



# DELETE POST (OWNER ONLY)
@router.delete(
    "/{post_id}"
)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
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


    if (post.user_id != current_user.id and current_user.role != "admin"):
            raise HTTPException(
            status_code=403,
            detail="Not allowed"
            )


    db.delete(post)
    db.commit()


    return {
        "message": "Post deleted"
    }