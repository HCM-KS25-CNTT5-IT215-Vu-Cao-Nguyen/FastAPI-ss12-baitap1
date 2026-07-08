from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "mysql+pymysql://root:karsir%4007@localhost:3306/fastapi_db"

enige = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autoflush = False,
    autocommit = False,
    bind = enige
)

class Base(DeclarativeBase):
    pass