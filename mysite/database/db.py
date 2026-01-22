from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.engine import create_engine


DB_URL = 'postgresql://postgres:admin@localhost/booking_app2'
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass