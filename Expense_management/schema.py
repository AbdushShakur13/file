
from datetime import datetime

from pydantic import BaseModel,Field
from typing import Optional


class expense_insert(BaseModel):
    Description:str
    amount:float= Field(gt=0)


class expense_response(BaseModel):
    id:int
    Description:str
    amount:float
    created_at:datetime

    class Config:
        from_attributes= True



class expense_update(BaseModel):
    Description:Optional[str]=None
    amount:Optional[float]=None



