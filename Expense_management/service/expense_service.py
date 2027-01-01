from model.expense_model import Expense
from repository.expense_repository import expense_repository
from schema import expense_insert, expense_response, expense_update


class expense_service:
    def __init__(self):
        self.repository=expense_repository()

    def insert_expense(self,expense_payload:expense_insert):
        model = Expense(**expense_payload.model_dump())
        db_response = self.repository.insert_expense(model)
        return expense_response.model_validate(db_response)

    def select_all_expense(self):
        db=self.repository.select_all_expense()
        Expense_List=[]
        for expense in db:
            Expense_List.append(expense_response.model_validate(expense))
        return Expense_List

    def delete_expense(self,expense_id:int):
        return self.repository.delete_expense(expense_id)

    def update_expense(self,expense_id:int, expense_payload:expense_update):
        exp_dict=expense_payload.model_dump(exclude_unset=True ,exclude_none=True)
        db_response=self.repository.update_expense(expense_id,exp_dict)
        return expense_response.model_validate(db_response)

    def max_expense(self):
        return self.repository.max_expense()

    def sum_expense(self):
        return self.repository.sum_expense()
