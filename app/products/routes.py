from typing import Annotated

from fastapi import APIRouter, status, Depends, Body, Path, Query
from sqlalchemy.orm import Session

from app.products.schemas import ProductFullData, ProductCreateForm, ProductUpdadeForm
from app.core.database import get_db
from app.products.services import create_product_service, delete_product_service, update_product_service, get_all_products_service, get_product_detail_service


router = APIRouter(
    prefix='/products',
    tags=['Products']
)



#==== Get ALL Products ====#
@router.get('/', response_model=list[ProductFullData], status_code=status.HTTP_200_OK)
def get_all_products_endpoint(
    db: Annotated[Session, Depends(get_db)],
    limit: Annotated[int, Query(description='total items limit')] = 100,
    skip: Annotated[int, Query(description='total items to skip')] = 0
):
    return get_all_products_service(db=db, limit=limit, skip=skip)

#==== Read ONE Product by ID ====#
@router.get('/{product_id}', response_model=ProductFullData, status_code=status.HTTP_200_OK)
def get_product_detail_endpoint(
    db: Annotated[Session, Depends(get_db)],
    product_id: Annotated[int, Path(..., description='ID of the product you want to see details')],
):
    return get_product_detail_service(db=db, product_id=product_id)


#==== Create Product ====#
@router.post('/', response_model=ProductFullData, status_code=status.HTTP_201_CREATED)
def create_product_endpoint(
    db: Annotated[Session, Depends(get_db)],
    product_inputs: Annotated[ProductCreateForm, Body(..., description='datas to enter for create new product')],
):
    return create_product_service(db=db, product_inputs=product_inputs)


#==== Delete Product by ID ====#
@router.delete('/{product_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_product_endpoint(
    db: Annotated[Session, Depends(get_db)],
    product_id: Annotated[int, Path(..., description='ID of the product you want to delete')],
    
):
    return delete_product_service(db=db, product_id=product_id)


#==== Update Product by ID ====#
@router.put('/{product_id}', response_model=ProductFullData, status_code=status.HTTP_200_OK)
def update_product_endpoint(
    db: Annotated[Session, Depends(get_db)],
    product_id: Annotated[int, Path(..., description='ID of the product you want to update')],
    product_inputs: Annotated[ProductUpdadeForm, Body(..., description='Inputs for update Product')],
):
    return update_product_service(db=db, product_id=product_id, product_inputs=product_inputs)