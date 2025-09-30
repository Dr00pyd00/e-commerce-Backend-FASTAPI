from sqlalchemy.orm import Session

from app.users.models import User
from app.carts.models import Cart, CartItem
from app.orders.models import Order, OrderItem
from app.orders.exceptions import error_no_cart_items


def create_order_from_cart(db: Session, user:User):
    
    cart_items = db.query(CartItem).filter(Cart.user_id == user.id).all()
    if not cart_items:
        raise error_no_cart_items
    
    new_order = Order(
        user_id=user.id,
        total_price=0
    )
    db.add(new_order)
    db.flush()
    
    total = 0
    for cart_item in cart_items:
        total  += cart_item.product.price * cart_item.quantity
        db.add(
            OrderItem(
                order_id= new_order.id,
                product_id= cart_item.product.id,
                quantity= cart_item.quantity,
                price= cart_item.product.price
            )
        )
        
    new_order.total_price = total
    
    # clear the cart:
    for cart_item in cart_items:
        db.delete(cart_item)
        
    
    db.commit()
    db.refresh(new_order)
    
    return new_order
    