# 1
from sqlalchemy import create_engine
#2
from sqlalchemy.ext.declarative import declarative_base
# 3
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

Base = declarative_base()


# function get_db
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()