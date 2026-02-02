from passlib.context import CryptContext
import hashlib

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")
class Hash():
    # we can also call this bcrypt function (give this funtion name as bcrypt)
    def hash_password(password: str) -> str:
        return pwd_cxt.hash(password)
    
    def verify(plain_password, hashed_password):
        return pwd_cxt.verify(plain_password, hashed_password)