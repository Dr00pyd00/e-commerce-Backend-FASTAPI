from pydantic import BaseModel
from app.carts.models import Cart, CartItem

    
class CartItemFullData(BaseModel):
    id : int
    cart_id : int
    product_id: int
    quantity : int
    
    class Config:
        from_attributes = True
    
    
    
class CartItemFullForm(BaseModel):
    cart_id : int
    product_id : int
    quantity : int
    
    
class CartItemQuantityForm(BaseModel):
    new_quantity : int
    
    
    
class CartFullData(BaseModel):
    id : int
    user_id : int
    items : list[CartItemFullData] = []
    
    class Config:
        from_attributes = True