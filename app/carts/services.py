

from sqlalchemy.orm import Session

from app.products.models import Product
from app.users.models import User
from app.carts.models import Cart, CartItem
from app.carts.crud import create_cart, delete_cart, create_cart_item, delete_cart_item, update_cart_item

from app.carts.exceptions import error_existing_cart, error_inexistant_cart, error_negative_quantity, error_inexistant_cart_item
from app.products.exceptions import inexistant_product




#=============================================#
#========== CART =============================#
#=============================================#


#==== create new cart ====#
def create_cart_service(db:Session, user:User):
    
    existing_cart = db.query(Cart).filter(Cart.user_id == user.id).first()
    if existing_cart:
        raise error_existing_cart
    
    return create_cart(db=db, user_id=user.id)


#==== delete a cart by ID ====#
def delete_cart_by_id_service(db:Session, cart_id:int):
        
        existing_cart = db.query(Cart).filter(Cart.id == cart_id).first()
        if existing_cart is None:
            raise error_inexistant_cart
        
        return delete_cart(db=db, cart_id=cart_id)
    

        
        
#=============================================#
#========== CART ITEM ========================#
#=============================================#


#==== create cart item ====#
def create_cart_item_service(db:Session, cart_id:int, product_id:int, quantity:int):
    
    if quantity < 0:
        raise error_negative_quantity
    
    existing_cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if existing_cart is None:
        raise error_inexistant_cart
    
    existing_product = db.query(Product).filter(Product.id == product_id).first()
    if existing_product is None:
        raise inexistant_product
    
    return create_cart_item(db=db, cart_id=cart_id, product_id=product_id, quantity=quantity)


#==== delete cart item ====#
def delete_cart_item_service(db:Session, cart_item_id:int):
    
    cart_item_to_delete = delete_cart_item(db=db, cart_item_id=cart_item_id)
    if cart_item_to_delete is None:
        raise error_inexistant_cart_item
    
    return cart_item_to_delete


#==== update cart item ====#
def update_cart_item_service(db:Session, cart_item_id:int, new_quantity:int):
    
    cart_item_to_update = update_cart_item(db=db, cart_item_id=cart_item_id, new_quantity=new_quantity)
    if cart_item_to_update is None:
        raise error_inexistant_cart_item
    
    return cart_item_to_update