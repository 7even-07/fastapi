from fastapi import HTTPException, status, Response
from sqlalchemy.orm import  Session
from ..import models
from ..schemas import UserSchema
from ..hashing import Hash

def create_user(request: UserSchema, db: Session):
    new_user = models.UserModel(name=request.name, email_addr=request.email_addr, password=Hash.hash_password(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def list_users(db: Session):
    users = db.query(models.UserModel).all()
    return users

def get_user(id: int, db: Session):
    user = db.query(models.UserModel).filter(models.UserModel.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f'No user found {id}')
    return user