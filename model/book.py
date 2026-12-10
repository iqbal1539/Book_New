from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class Book(Base):
    __tablename__ = "book"
    id = Column(Integer, primary_key=True)
    name = Column(String(80),nullable=False)
    isbn = Column( String(60), nullable=False, unique=True)
    category = Column(String(80))
    quantity = Column(Integer)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)