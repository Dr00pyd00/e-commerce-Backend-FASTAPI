from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.users.models import User
from app.users.schemas import UserFormCreate, UserFormLogin
from app.users.crud import create_user, get_user_by_email, get_all_user
from app.users.utils import hash_pw, verify_pw
from app.users.exceptions import existing_email_exception, invalids_cred_error
from app.core.schemas import DataForCreateTokenAccess, TokenHeader
from app.users.constants import UserRoles
from app.core.security import create_access_token
from app.users.constants import UserRoles



#==== Create New User =====#
def create_user_service(db:Session, user_inputs:UserFormCreate):
    
    dict_user_inputs = user_inputs.model_dump()
    dict_user_inputs['password'] = hash_pw(dict_user_inputs['password'])
    dict_user_inputs['role'] = UserRoles.USER
    
    existing_email = db.query(User).filter(User.email == user_inputs.email).first()
    if existing_email:
        raise existing_email_exception
        
    try:
        return create_user(db=db, user_inputs=dict_user_inputs)
        
    except IntegrityError as e:
        print(e)
        db.rollback()
        raise existing_email_exception
        
        
        
    
#==== LOGIN ====#
def login_service(db:Session, user_inputs:UserFormLogin):
    
    user = get_user_by_email(db=db, user_email=user_inputs.email)
    if user is None or not verify_pw(plain_pw=user_inputs.password, hashed_pw=user.password):
        raise invalids_cred_error
    
    token_data = DataForCreateTokenAccess(sub=user.email, role=user.role)
    token = create_access_token(data=token_data)
    print(TokenHeader(access_token=token))
    
    return TokenHeader(access_token=token)



#=== get all users ====#  TEST
def get_all_service(db:Session):
    return get_all_user(db=db)