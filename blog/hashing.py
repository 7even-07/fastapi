from passlib.context import CryptContext
import hashlib

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")
class Hash():
    def hash_password(password: str) -> str:
        return pwd_cxt.hash(
            hashlib.sha256(password.encode("utf-8")).hexdigest()
        )