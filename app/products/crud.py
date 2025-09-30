
from sqlalchemy.orm import Session

from app.products.schemas import ProductCreateForm, ProductUpdadeForm
from app.products.models import Product


#=== Create New Product ====#
def create_product(db:Session, product_inputs:ProductCreateForm ) -> Product:
    dict_inputs = product_inputs.model_dump()
    new_product = Product(**dict_inputs)
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


#==== Delete Product by ID ====#
def delete_product(db:Session, product_id:int) -> Product | None:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    
    db.delete(product)
    db.commit()
    return product

#==== Update Product by ID ====#
def update_product(db:Session, product_id:int, product_inputs:ProductUpdadeForm ) -> Product | None:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    
    for parameter, value in product_inputs.model_dump(exclude_unset=True).items():
        setattr(product, parameter, value)
        
    db.commit()
    db.refresh(product)
    
    return product


#==== Read ALL Products ===#
def get_all_products(
    db:Session,
    limit:int = 100,
    skip:int = 0,  
    ) -> list[Product] :
    
    query = db.query(Product)
    return query.offset(skip).limit(limit).all()
    
#==== Read ONE Product by ID ====#
def get_product_detail(
    db:Session,
    product_id:int
) -> Product | None:
    
    product = db.query(Product).filter(Product.id == product_id).first()    
    return product
    
    