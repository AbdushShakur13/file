from fastapi import FastAPI
from database import Base, engine
from model.book_model import Book
from controller.book_controller import router

app = FastAPI(title="Expense Manager")
Base.metadata.create_all(bind=engine)
app.include_router(router)


