from sqlalchemy import Column, Integer, String

from database import Base
class Book(Base):
    __tablename__ = "book"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    author = Column(String(100), nullable=False)
    status = Column(String(100), nullable=False)