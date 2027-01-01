from database import SessionLocal
from model.expense_model import Expense
from sqlalchemy import func


class expense_repository:
    def __init__(self):
        self.connection=SessionLocal()

    def insert_expense(self,expense_payload:Expense):
        self.connection.add(expense_payload)
        self.connection.flush()
        self.connection.commit()
        self.connection.refresh(expense_payload)
        return expense_payload

    def select_all_expense(self):
        return self.connection.query(Expense).all()

    def delete_expense(self,expense_id:int):
        exp=self.connection.query(Expense).filter(Expense.id==expense_id).first()
        if exp:
            self.connection.delete(exp)
            self.connection.commit()
            return "Expense deleted successfully"
        return "expense not found"


    def update_expense(self,expense_id:int, expense_payload:dict):
        expense=self.connection.query(Expense).filter(Expense.id==expense_id).first()
        if not expense:
            return "expense not found"
        for key, value in expense_payload.items():
            setattr(expense, key, value)
        self.connection.commit()
        self.connection.refresh(expense)
        return expense

    def max_expense(self):
        return self.connection.query(Expense).order_by(Expense.amount.desc()).first()

    def sum_expense(self):
        total=self.connection.query(func.sum(Expense.amount)).scalar()
        return float(total) if total is not None else 0.0




