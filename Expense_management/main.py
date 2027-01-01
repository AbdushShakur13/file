from fastapi import FastAPI
from database import Base,engine
from model.expense_model import Expense
from controller.expense_controller import router


app=FastAPI()
Base.metadata.create_all(engine)

app.include_router(router)