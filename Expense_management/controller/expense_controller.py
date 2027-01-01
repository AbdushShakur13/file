from fastapi import APIRouter,status
from schema import expense_insert,expense_update
from service.expense_service import expense_service

router=APIRouter()

@router.post("/",status_code=status.HTTP_201_CREATED)
def insert_expense(expense_payload:expense_insert):
    service=expense_service()
    return service.insert_expense(expense_payload)

@router.get("/",status_code=status.HTTP_200_OK)
def select_all_expenses():
    service=expense_service()
    return service.select_all_expense()

@router.delete("/{expense_id}",status_code=status.HTTP_200_OK)
def delete_expense(expense_id:int):
    service=expense_service()
    return service.delete_expense(expense_id)

@router.patch("/Update_expense/{expense_id}",status_code=status.HTTP_200_OK)
def update_expense(expense_id:int,expense_payload:expense_update):
    service=expense_service()
    return service.update_expense(expense_id,expense_payload)

@router.get("/max expense",status_code=status.HTTP_200_OK)
def max_expense():
    service=expense_service()
    return service.max_expense()

@router.get("/sum of expense",status_code=status.HTTP_200_OK)
def sum_expense():
    service=expense_service()
    return service.sum_expense()
