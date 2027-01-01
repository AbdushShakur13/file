from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

EXPENSE_URL="mysql+pymysql://root:root@localhost:3306/personal_expense_db"
engine=create_engine(EXPENSE_URL)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)


Base=declarative_base()



