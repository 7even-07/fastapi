from fastapi import APIRouter, Depends, status, Response, HTTPException
from ..database import get_db
from typing import List
from ..schemas import  UserSchema, UserResponse
from ..import models
from sqlalchemy.orm import Session
from ..hashing import Hash
from ..repository import user


router = APIRouter(
    prefix="/user",
    tags=['user']
)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(request: UserSchema, db: Session = Depends(get_db)):
    return user.create_user(request, db)

@router.get("/", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return user.list_users(db)

@router.get("/{id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
def get_user(id: int, db: Session = Depends(get_db)):
    return user.get_user(id, db)