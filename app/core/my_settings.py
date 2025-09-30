from pydantic_settings import BaseSettings


class MySettings(BaseSettings):
    DATABASE_URL_POSTGRESQL : str
    SECRET_KEY : str
    ALGORITHM : str
    EXPIRE_TOKEN_MINUTES : int
    
    class Config:
        env_file = './.env'

        
my_settings = MySettings() #type:ignore