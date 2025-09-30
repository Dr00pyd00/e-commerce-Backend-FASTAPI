from pydantic import BaseModel
from datetime import datetime


class ProductFullData(BaseModel):
    id : int
    name : str
    description : str | None = None
    price : float
    stock : int
    created_at : datetime
    updated_at : datetime
    

class ProductCreateForm(BaseModel):
    name : str
    description : str | None = None
    price : float = 0.0
    stock : int = 0
    
    
class ProductUpdadeForm(BaseModel):
    name : str | None = None
    description : str | None = None
    price : float | None = None 
    stock : int | None = None 
    
    
    