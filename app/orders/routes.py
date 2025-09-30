from typing import Annotated

from fastapi import APIRouter, status, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.users.models import User
from app.orders.models import Order
from app.orders.schemas import OrderUserOutput, ItemOrderFront
from app.orders.services import create_order_from_cart
from app.users.utils import role_required
from app.users.constants import UserRoles
from app.orders.utils import OrderStatus

router = APIRouter(
    prefix='/orders',
    tags=['Orders']
)


#________________ For simple users _______________________#

#==== Start the command ====#
@router.post('/create_order', status_code=status.HTTP_201_CREATED, response_model=OrderUserOutput)
def create_order(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)]
):
    return create_order_from_cart(db=db, user=current_user)



@router.get('/me', response_model=list[OrderUserOutput])
def get_my_orders(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)]
):
    return db.query(Order).filter(Order.user_id == current_user.id).all()




#___________ For admins ________________#

@router.get('/', response_model=list[OrderUserOutput])
def get_all_orders(
    db: Annotated[Session, Depends(get_db)],
    current_admin: Annotated[User, Depends(role_required(UserRoles.ADMIN))]
    ):
    return db.query(Order).all()


@router.patch('/{order_id}/status', response_model=OrderUserOutput)
def update_order_status_admin(
    order_id: int,
    new_status: OrderStatus,
    db: Annotated[Session, Depends(get_db)],
    current_admin: Annotated[User, Depends(role_required(UserRoles.ADMIN))]
):  
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail='Order not found')
    order.status = new_status
    db.commit()
    db.refresh(order)
    return order