
from sqlalchemy.orm import Session

from app.orders.exceptions import error_inexistant_order, error_inexistant_order_item
from app.orders.models import Order, OrderItem



#=====================#
#====== ORDER ========#
#=====================#

#==== Create Order ====#
def create_empty_order(db: Session, user_id:int, total_price:int = 0, ):
    new_order = Order(
        user_id=user_id,
        total_price=total_price,
    )
    

    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    
    return new_order


#==== Delete Order ====#
def delete_order_by_id(db: Session, user_id:int):
    
    order_to_delete = db.query(Order).filter(Order.user_id == user_id).first()
    if not order_to_delete:
        raise error_inexistant_order
    
    db.delete(order_to_delete)
    db.commit()
    
    return order_to_delete


#==== Get Order by ID ====#
def get_order_by_id(db:Session, order_id:int):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise error_inexistant_order
    return order


#==== Update the total of order item in a order ====#
def update_order_total_price(db:Session, order_id:int):
    order = get_order_by_id(db=db, order_id=order_id)
    total = sum(item.price * item.quantity for item in order.items)
    order.total_price = total
    db.commit()
    db.refresh(order)
    return order


#==== Update Order Status ====#
def update_order_status(db:Session, order_id:int, new_status:str):
    order_to_update = db.query(Order).filter(Order.id == order_id).first()
    if not order_to_update:
        raise error_inexistant_order
    order_to_update.status = new_status
    db.commit()
    db.refresh(order_to_update)
    
    return order_to_update



#=====================#
#==== ORDER ITEM  ====#
#=====================#


#==== Create OrderItem ====#
def create_or_update_order_item(db:Session, order_id:int, product_id:int, quantity:int, price:float):
    
    existant_product_in_order_item = (
        db.query(OrderItem)
        .filter(OrderItem.order_id == order_id, OrderItem.product_id == product_id)
        .first()
    )
    
    if existant_product_in_order_item:
        existant_product_in_order_item.quantity += quantity
        db.commit()
        db.refresh(existant_product_in_order_item)
        update_order_total_price(db=db, order_id=order_id)
        return existant_product_in_order_item
        
    else:
    
        new_order_item = OrderItem(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity,
            price=price
        )
        
        db.add(new_order_item)
        db.commit()
        db.refresh(new_order_item)
        update_order_total_price(db=db, order_id=order_id)
        
        return new_order_item

#==== Delete OrderItem ====#
def delete_order_item_by_id(db:Session, order_item_id:int):
    
    order_item_to_delete = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not order_item_to_delete:
        raise error_inexistant_order_item
    
    db.delete(order_item_to_delete)
    db.commit()
    
    update_order_total_price(db=db, order_id=order_item_to_delete.order_id)
    
    return order_item_to_delete


#==== Update quantity of OrderItem ====#
def update_order_item_quantity(db:Session, order_item_id:int, new_quantity:int):
    
    order_item_to_update = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not order_item_to_update:
        raise error_inexistant_order_item
    
    order_item_to_update.quantity = new_quantity
    db.commit()
    db.refresh(order_item_to_update)
    
    update_order_total_price(db=db, order_id=order_item_to_update.order_id)
    
    return order_item_to_update




#=== Get all OrderItems of one Order ====#
def get_order_items_by_order_id(db:Session, order_id:int):
    return db.query(OrderItem).filter(OrderItem.order_id == order_id).all()

#==== Get OrderItem by ID ====#
def get_order_item_by_id(db:Session, order_item_id:int):
    order_item = db.query(OrderItem).filter(OrderItem.id == order_item_id).first()
    if not order_item:
        raise error_inexistant_order_item
    return order_item