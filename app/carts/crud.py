from sqlalchemy.orm import Session

from app.carts.models import Cart, CartItem
from app.users.models import User



#=============================================#
#========== CART =============================#
#=============================================#

#==== get cart by cart_id ====#
def get_cart_by_id(db:Session, cart_id:int):
    return db.query(Cart).filter(Cart.id == cart_id).first()

#==== get cart by user_id ====#
def get_cart_by_user_id(db:Session, user_id:int):
    return db.query(Cart).filter(Cart.user_id == user_id).first()

#==== create new cart ====#
def create_cart(db:Session, user_id:int):
    new_cart = Cart(user_id=user_id)
    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)
    return new_cart


#==== delete cart ====#
def delete_cart(db:Session, cart_id:int):
    
    cart_to_delete = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart_to_delete:
        return None
    
    db.delete(cart_to_delete)
    db.commit()
    return cart_to_delete



#=============================================#
#========== CART ITEM ========================#
#=============================================#


#==== get cart by cart_item_id ====#
def get_cart_item_by_id(db:Session, cart_item_id:int):
    return db.query(CartItem).filter(CartItem.id == cart_item_id).first()

#==== get all cart_items ====#
def get_all_cart_items(db:Session, cart_id:int):
    return db.query(CartItem).filter(CartItem.cart_id == cart_id).all()

#==== create cart item ====#
def create_cart_item(db:Session,cart_id:int, product_id:int, quantity:int):
    
    new_cart_item = CartItem(cart_id=cart_id, product_id=product_id, quantity=quantity)

    db.add(new_cart_item)
    db.commit()
    db.refresh(new_cart_item)
    return new_cart_item

#==== delete cart item ====#
def delete_cart_item(db:Session, cart_item_id:int):
    cart_item_to_delete = db.query(CartItem).filter(CartItem.id == cart_item_id).first()
    if not cart_item_to_delete:
        return None
    db.delete(cart_item_to_delete)
    db.commit()
    return cart_item_to_delete

#==== update cart item ====#
def update_cart_item(db:Session, cart_item_id:int, new_quantity:int):
    
    cart_item_to_update = db.query(CartItem).filter(CartItem.id == cart_item_id).first()
    
    if not cart_item_to_update:
        return None
    
    cart_item_to_update.quantity = new_quantity
    db.commit()
    db.refresh(cart_item_to_update)
    return cart_item_to_update