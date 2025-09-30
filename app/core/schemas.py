from datetime import datetime

from pydantic import BaseModel


class DataForCreateTokenAccess(BaseModel):
    sub : str   #email
    role : str
    
class DataOfAccessToken(BaseModel):
    sub : str   #email
    role : str
    iat : datetime
    exp : datetime
    
    
class TokenHeader(BaseModel):
    access_token : str
    token_type : str = 'bearer'