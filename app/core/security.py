from datetime import datetime, timedelta, timezone

from jose import jwt, JWTError
from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

from app.users.models import User
from app.core.database import get_db
from app.core.my_settings import my_settings
from app.core.schemas import DataForCreateTokenAccess, DataOfAccessToken
from app.core.exceptions import invalid_cred_exception


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")


#==== Create Access Token ====#
def create_access_token(data:DataForCreateTokenAccess) -> str:
    
    to_encode = data.model_dump()
    
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=my_settings.EXPIRE_TOKEN_MINUTES)
    
    to_encode.update(
        {'exp':expire, 'iat':now}
        )
    
    access_token = jwt.encode(
                            claims=to_encode,
                            key=my_settings.SECRET_KEY,
                            algorithm=my_settings.ALGORITHM
                            )
    return access_token


#==== Verify Access Token ====#
def verify_access_token(token:str) -> DataOfAccessToken:
    
    try:
        payload = jwt.decode(
                            token=token,
                            key=my_settings.SECRET_KEY,
                            algorithms=[my_settings.ALGORITHM]
                            )
        user_email = payload.get('sub')
        if not user_email:
            raise invalid_cred_exception
        return DataOfAccessToken(**payload)
    except JWTError:
        raise invalid_cred_exception
    
    
def get_current_user(token:str = Depends(oauth2_scheme), db:Session = Depends(get_db)) -> User:
    
    token_data = verify_access_token(token=token)
    user = db.query(User).filter(User.email == token_data.sub).first()
    
    if not user:
        raise invalid_cred_exception
    
    return user
    