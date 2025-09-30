from typing import Annotated

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.products.exceptions import inexistant_product, product_name_already_exist, negative_product_stock
from app.products.schemas import ProductCreateForm, ProductUpdadeForm
from app.products.models import Product
from app.products.crud import create_product, delete_product, update_product, get_all_products, get_product_detail


#==== Create New Product ===#
def create_product_service(db:Session, product_inputs:ProductCreateForm) -> Product:
    
    if product_inputs.stock < 0:
        raise negative_product_stock
    
    try:
        new_product = create_product(db, product_inputs)
        return new_product
    
    except IntegrityError:
        db.rollback()
        raise product_name_already_exist
        
        
#==== Delete Product by ID ====#
def delete_product_service(db:Session, product_id:int) -> None:
    
    deleted_product = delete_product(db=db, product_id=product_id)
    if not deleted_product:
        raise inexistant_product
    
    return 

#==== Update Product by ID ====#
def update_product_service(db:Session, product_id:int, product_inputs:ProductUpdadeForm ) -> Product:
    
    updated_product = update_product(db=db, product_id=product_id, product_inputs=product_inputs)
    if not updated_product:
        raise inexistant_product
        
    return updated_product


#==== Get ALL Products ====#
def get_all_products_service(
    db:Session,
    limit:int = 100,
    skip:int = 0,  
    ) -> list[Product]:
    
    return get_all_products(db=db, limit=limit,skip=skip)


#==== Read ONE Product by ID ====#
def get_product_detail_service(
    db:Session,
    product_id:int
) -> Product :
    
    product = get_product_detail(db=db, product_id=product_id)
    if not product:
        raise inexistant_product
        
    return product
    