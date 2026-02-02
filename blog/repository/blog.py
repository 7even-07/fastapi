from fastapi import HTTPException, status, Response
from sqlalchemy.orm import Session
from ..import models
from ..schemas import Blog


def create(request: Blog, db: Session):
    new_blog = models.BlogModel(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def blog_list(db: Session):
    blogs = db.query(models.BlogModel).all()
    return blogs


def blog_item(id: int, response: Response ,db: Session):
    # blog = db.query(models.BlogModel).get(id)
    blog = db.query(models.BlogModel).filter(models.BlogModel.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f'blog with this {id} is not available.')
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'blog with this {id} is not available.'}
    return blog

def update(id: int,request: Blog, db: Session):
    blog = db.query(models.BlogModel).filter(models.BlogModel.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'the {id} which your looking for is doesnt exit.')
    blog.title = request.title
    blog.body = request.body
    db.commit()
    db.refresh(blog)
    return blog

def delete_item(id: int, db: Session):
    db.query(models.BlogModel).filter(models.BlogModel.id==id).delete(synchronize_session=False)
    db.commit()
    return {"data": "data is successfully deleted."}