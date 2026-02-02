from fastapi import APIRouter, Depends, status, Response, HTTPException
from ..database import get_db
from typing import List
from ..schemas import  Blog, ShowBlog
from ..import models
from sqlalchemy.orm import Session
from ..repository import blog
from .oauth2 import get_current_user



router = APIRouter(
    prefix="/blog",
    tags=['blog']
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create(request: Blog, db: Session = Depends(get_db), current_user: Session = Depends(get_current_user)):
    return blog.create(request, db)

@router.get("/", response_model=List[ShowBlog])
def list(db: Session = Depends(get_db), current_user: Session = Depends(get_current_user)):
    return blog.blog_list(db)


@router.get("/{id}", status_code=200, response_model=ShowBlog)
def blog_item(id: int, response: Response ,db: Session = Depends(get_db), current_user: Session = Depends(get_current_user)):
    return blog.blog_item(id, response, db)

@router.put("/{id}")
def update(id: int,request: Blog, db: Session = Depends(get_db), current_user: Session = Depends(get_current_user)):
    return blog.update(id, request, db)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int, db: Session = Depends(get_db), current_user: Session = Depends(get_current_user)):
    return blog.delete_item(id, db)
