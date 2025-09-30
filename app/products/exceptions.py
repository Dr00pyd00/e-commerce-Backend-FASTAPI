from fastapi import HTTPException, status



inexistant_product = HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Product does not exist'
        )



product_name_already_exist = HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Product with this name already exist'           
        )



negative_product_stock = HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='product stock can\'t be negatif'
        )