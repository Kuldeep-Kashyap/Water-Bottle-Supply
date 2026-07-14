from sqlalchemy.orm import Session
from app.models.order import Order
from app.schemas.order import OrderCreate
from fastapi import HTTPException, status

def create_order(db: Session, user_id: int, order_in: OrderCreate) -> Order:
    db_order = Order(
        user_id=user_id,
        cans_count=order_in.cans_count,
        delivery_address=order_in.delivery_address,
        status="pending"
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_user_orders(db: Session, user_id: int):
    return db.query(Order).filter(Order.user_id == user_id).order_by(Order.created_at.desc()).all()

def update_order_status(db: Session, order_id: int, new_status: str) -> Order:
    db_order = db.query(Order).filter(Order.id == order_id).first()
    
    if not db_order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )
        
    db_order.status = new_status
    db.commit()
    db.refresh(db_order)
    return db_order