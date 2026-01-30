from fastapi import APIRouter, Depends, status, Response, HTTPException
from ..database import get_db
from typing import List
from ..schemas import  Blog, ShowBlog
from ..import models
from sqlalchemy.orm import Session



router = APIRouter()

@router.post("/blog", status_code=status.HTTP_201_CREATED, tags=['blogs'])
def create(request: Blog, db: Session = Depends(get_db)):
    new_blog = models.BlogModel(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

@router.get("/blogs", response_model=List[ShowBlog], tags=['blogs'])
def list(db: Session = Depends(get_db)):
    blogs = db.query(models.BlogModel).all()
    return blogs


@router.get("/blogs/{id}", status_code=200, response_model=ShowBlog, tags=['blogs'])
def blog_item(id: int, response: Response ,db: Session = Depends(get_db)):
    # blog = db.query(models.BlogModel).get(id)
    blog = db.query(models.BlogModel).filter(models.BlogModel.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f'blog with this {id} is not available.')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'blog with this {id} is not available.'}
    return blog

@router.put("/blog/{id}", tags=['blogs'])
def update(id: int,request: Blog, db: Session = Depends(get_db)):
    blog = db.query(models.BlogModel).filter(models.BlogModel.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'the {id} which your looking for is doesnt exit.')
    blog.title = request.title
    blog.body = request.body
    db.commit()
    db.refresh(blog)
    return blog

@router.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=['blogs'])
def delete_item(id: int, db: Session = Depends(get_db)):
    db.query(models.BlogModel).filter(models.BlogModel.id==id).delete(synchronize_session=False)
    db.commit()
    return {"data": "data is successfully deleted."}
