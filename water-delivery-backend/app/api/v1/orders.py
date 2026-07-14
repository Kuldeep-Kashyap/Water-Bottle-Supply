from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.order import OrderStatusUpdate # Add this to your imports at the top
from app.schemas.order import OrderCreate, OrderResponse
from app.services import order_service
from app.api.dependencies import get_db, get_current_user, get_current_admin_user
from app.models.user import User

router = APIRouter()

@router.post("/", response_model=OrderResponse, status_code=201)
def place_order(
    order_in: OrderCreate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user) # <-- The Security Guard!
):
    """Place a new order for 20L water cans."""
    return order_service.create_order(db, current_user.id, order_in)

@router.get("/", response_model=List[OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    """Get all past and current orders for the logged-in user."""
    return order_service.get_user_orders(db, current_user.id)

@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_status(
    order_id: int,
    status_update: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user) # <-- The stricter guard!
):
    """
    Update the status of an order. Restricted to Admins only.
    """
    return order_service.update_order_status(db, order_id, status_update.status)