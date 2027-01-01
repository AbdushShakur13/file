
from datetime import datetime,timezone
from sqlalchemy import Column,Integer,String,DateTime,Float

from database import Base




class Expense(Base):
    __tablename__="expenses"
    id=Column(Integer,primary_key=True,autoincrement=True)
    Description=Column(String(100),nullable=False)
    amount=Column(Float,nullable=False)
    created_at=Column(DateTime,nullable=False,default=lambda:datetime.now())




