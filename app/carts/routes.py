
from typing import Annotated

from fastapi import APIRouter, status, Depends, Body, Path
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.users.models import User
from app.core.database import get_db
from app.carts.schemas import CartFullData, CartItemFullData, CartItemFullForm, CartItemQuantityForm
from app.carts.services import create_cart_service, delete_cart_by_id_service, create_cart_item_service, delete_cart_item_service, update_cart_item_service



router = APIRouter(
    prefix='/carts',
    tags=['Carts and CartItems']
)



#=============================================#
#========== CART =============================#
#=============================================#


#==== create new cart ====#
@router.post('/cart', status_code=status.HTTP_201_CREATED, response_model=CartFullData)
def create_cart_endpoint(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)]
):
    return create_cart_service(db=db, user=current_user)


#==== delete a cart by ID ====#
@router.delete('/cart/{cart_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_by_id_endpoint(
    db: Annotated[Session, Depends(get_db)],
    cart_id: Annotated[int, Path(..., description='cart ID you want to delete')]
):
    return delete_cart_by_id_service(db=db, cart_id=cart_id)




#=============================================#
#========== CART ITEM ========================#
#=============================================#


#==== create cart item ====#
@router.post('/cartitem', status_code=status.HTTP_201_CREATED, response_model=CartItemFullData)
def create_cart_item_endpoint(
    db: Annotated[Session, Depends(get_db)], 
    cart_item_data: Annotated[CartItemFullForm, Body(..., description='all inputs for create a new cart item')]
    
):
    return create_cart_item_service(db=db, **cart_item_data.model_dump())


#==== delete cart item ====#
@router.delete('/cartitem/{cart_item_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_item_by_id_endpoint(
    db: Annotated[Session, Depends(get_db)],
    cart_item_id: Annotated[int, Path(..., description='ID of the cart item you want to delete')]
):
    delete_cart_item_service(db=db, cart_item_id=cart_item_id)
    return


#==== update cart item ====#
@router.put('/cartitem/{cart_item_id}', status_code=status.HTTP_200_OK, response_model=CartItemFullData)
def update_cart_item_by_id_endpoint(
    db: Annotated[Session, Depends(get_db)],
    cart_item_id: Annotated[int, Path(..., description='ID of the cart item you want to update')],
    cart_new_quantity: Annotated[CartItemQuantityForm, Body(..., description='the quantity you want to update')]
):
    return update_cart_item_service(db=db, cart_item_id=cart_item_id, new_quantity=cart_new_quantity.new_quantity)