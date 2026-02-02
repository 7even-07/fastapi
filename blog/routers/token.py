
from datetime import datetime, timedelta
from jose import JWTError, jwt
from ..schemas import TokenData


SECRET_KEY = "9f3c6a1e7b2d4c8f9a0b3e5d6f7a8c9d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# This function will help to verify the token
def verify_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email_addr = payload.get("sub")
        if email_addr is None:
            raise credentials_exception
        token_data = TokenData(email_addr=email_addr)
    except JWTError:
        raise credentials_exception