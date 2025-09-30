
from fastapi import FastAPI

from app.core.my_settings import my_settings
from app.products.routes import router as products_router
from app.users.routes import router as users_router
from app.carts.routes import router as carts_router



app = FastAPI()

#==== Routers Include ====#
app.include_router(products_router)
app.include_router(users_router)
app.include_router(carts_router)