from typing import Annotated

from fastapi import APIRouter, HTTPException, status, Depends, Body
from sqlalchemy.orm import Session

from app.users.schemas import UserFullDataWIthoutPassword, UserFormCreate, UserFormLogin
from app.core.database import get_db
from app.users.services import create_user_service, login_service, get_all_service
from app.core.schemas import TokenHeader
from app.users.constants import UserRoles
from app.core.security import get_current_user
from app.users.models import User


router = APIRouter(
    prefix='/users',
    tags=['Users']
)

#==== Create New User ====#
@router.post('/register', status_code=status.HTTP_201_CREATED, response_model=UserFullDataWIthoutPassword)
def create_user_endpoint(
    db: Annotated[Session, Depends(get_db)],
    user_inputs: Annotated[UserFormCreate, Body(..., description='inputs for create new user')]
):
    return create_user_service(db=db, user_inputs=user_inputs)


#==== LOGIN ====#
@router.post('/login', response_model=TokenHeader, status_code=status.HTTP_200_OK)
def login_endpoint(
    db: Annotated[Session, Depends(get_db)],
    user_inputs: Annotated[UserFormLogin, Body(..., description='inputs for login')]
):
    return login_service(db=db, user_inputs=user_inputs)



@router.get('/', response_model=list[UserFullDataWIthoutPassword])
def get_all_users_endpoint(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)]
):
    print(current_user.email)
    return get_all_service(db=db)