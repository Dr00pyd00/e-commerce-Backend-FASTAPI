
from fastapi import Depends, HTTPException, status
from passlib.context import CryptContext

from app.core.security import get_current_user
from app.users.models import User


#==== Password hash ====#
pw_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

# hash the password:
def hash_pw(plain_pw:str) -> str:
    return pw_context.hash(plain_pw)

# verify the password:
def verify_pw(plain_pw:str, hashed_pw:str) -> bool:
    return pw_context.verify(secret=plain_pw, hash=hashed_pw)




#==== For allow some rights ====#
def role_required(*allowed_roles: str):
    def dependency(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f'Access denied for role: {current_user.role}'
            )
        return current_user
    return dependency





