
from fastapi import HTTPException, status

error_no_cart_items = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail='No data in cart'
)


error_inexistant_order = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail='Order not exist'
)

error_inexistant_order_item = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail='OrderItem not exist'
)