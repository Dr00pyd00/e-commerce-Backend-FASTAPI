from pydantic import BaseModel
from app.orders.utils import OrderStatus




class ItemOrderFront(BaseModel):
    product_id : int
    quantity : int
    price : float


class OrderUserOutput(BaseModel):
    user_id : int
    total_price : float
    status : OrderStatus
    items : list[ItemOrderFront]
    