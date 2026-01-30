from fastapi import APIRouter, Depends, status, Response, HTTPException
from ..database import get_db
from typing import List
from ..schemas import  UserSchema, UserResponse
from ..import models
from sqlalchemy.orm import Session
from ..hashing import Hash


router = APIRouter()


@router.post("/user", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=['users'])
def create_user(request: UserSchema, db: Session = Depends(get_db)):
    new_user = models.UserModel(name=request.name, email_addr=request.email_addr, password=Hash.hash_password(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/user", response_model=List[UserResponse], tags=['users'])
def list_users(db: Session = Depends(get_db)):
    users = db.query(models.UserModel).all()
    return users

@router.get("/user/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK, tags=['users'])
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.UserModel).filter(models.UserModel.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f'No user found {id}')
    return user