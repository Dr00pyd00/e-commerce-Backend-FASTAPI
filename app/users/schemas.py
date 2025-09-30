from datetime import datetime

from pydantic import BaseModel, EmailStr

from app.users.constants import UserRoles

class UserFullData(BaseModel):
    id : int
    email : EmailStr
    username : str
    phone_number : str
    password : str
    role : str
    
class UserFullDataWIthoutPassword(BaseModel):
    id : int
    email : EmailStr
    username : str | None = None
    phone_number : str | None = None
    role : str
    
    class Config:
        from_attributes = True
    
    
class UserFormLogin(BaseModel):
    email : EmailStr
    password : str
    
    
class UserFormCreate(BaseModel):
    email : EmailStr
    password : str
    
    username : str | None = None 
    phone_number : str | None = None 
