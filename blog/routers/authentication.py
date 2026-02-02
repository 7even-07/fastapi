from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from ..schemas import Login
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import UserModel
from ..hashing import Hash
from .import token
router = APIRouter(

    tags=['authentication']
)

@router.post("/login")
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.email_addr == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid credentials.")
    if not Hash.verify(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect password.")
    access_token = token.create_access_token(data={"sub": user.email_addr})
    return {"access_token": access_token, "token_type":"bearer"}
