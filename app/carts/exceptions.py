

from fastapi import HTTPException, status



error_existing_cart = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail='User already have Cart'
)



error_inexistant_cart = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail='Inexistant Cart'
)


error_negative_quantity = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail='Quantity can\'t be negatif number'
)



error_inexistant_cart_item = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail='Inexistant CartItem'
)