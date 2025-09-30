
from sqlalchemy.orm import Session

from app.users.models import User
from app.users.schemas import UserFormCreate






#==== Create New User =====#
def create_user(db:Session, user_inputs:dict) -> User:
    
    new_user = User(**user_inputs)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


#==== LOGIN ====#
def get_user_by_email(db:Session, user_email:str) -> User | None:
    return db.query(User).filter(User.email == user_email).first()



#=== get all users ====#
def get_all_user(db:Session):
    return db.query(User).all()