from fastapi import APIRouter
from app.api.v1 import users, orders, auth, payments, plants

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(orders.router, prefix="/orders", tags=["Orders"])
api_router.include_router(plants.router, prefix="/plants", tags=["Plants"])
# api_router.include_router(payments.router, prefix="/payments", tags=["Payments"])