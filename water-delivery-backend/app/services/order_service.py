from datetime import datetime, time
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException, status
from geoalchemy2.elements import WKTElement

from app.models.order import Order
from app.models.plant import WaterPlant
from app.schemas.order import OrderCreate
from app.core.config import settings

def create_order(db: Session, user_id: int, order_in: OrderCreate) -> Order:
    # -------------------------------------------------------------
    # Rule 1: Minimum Order Quantity (MOQ) Check
    # -------------------------------------------------------------
    MIN_ORDER_CANS = getattr(settings, "MIN_ORDER_CANS", 2)
    if order_in.cans_count < MIN_ORDER_CANS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Minimum order quantity is {MIN_ORDER_CANS} cans per delivery."
        )

    # -------------------------------------------------------------
    # Rule 2: Locate Nearest Active Micro-Hub / Water Plant
    # -------------------------------------------------------------
    customer_point_wkt = f"POINT({order_in.longitude} {order_in.latitude})"
    customer_geom = func.ST_GeomFromText(customer_point_wkt, 4326)

    distance_col = func.ST_DistanceSphere(WaterPlant.location, customer_geom).label("distance")
    
    nearest_plant_info = (
        db.query(WaterPlant, distance_col)
        .filter(WaterPlant.is_active == True)
        .order_by(distance_col)
        .first()
    )

    if not nearest_plant_info:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="No active water plants are currently in the system."
        )

    nearest_plant, distance_in_meters = nearest_plant_info

    # -------------------------------------------------------------
    # Rule 3: Enforce Distance Radius (e.g., 3000m or 4000m)
    # -------------------------------------------------------------
    max_radius = getattr(settings, "MAX_DELIVERY_RADIUS_METERS", 3000)
    if distance_in_meters > max_radius:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sorry, our nearest plant ({nearest_plant.name}) is {int(distance_in_meters)} meters away. We only deliver within {max_radius} meters."
        )

    # -------------------------------------------------------------
    # Rule 4: Vehicle Payload & Slot Capacity Check
    # -------------------------------------------------------------
    # Calculate total active cans assigned to this hub today
    today_start = datetime.combine(datetime.utcnow().date(), time.min)
    
    current_cans_today = (
        db.query(func.coalesce(func.sum(Order.cans_count), 0))
        .filter(
            Order.water_plant_id == nearest_plant.id,
            Order.status.in_(["pending", "processing", "out_for_delivery"]),
            Order.created_at >= today_start
        )
        .scalar()
    )

    # Example: Daily capacity limit for one EV mini-truck route (e.g., 100 cans)
    MAX_DAILY_PLANT_CAPACITY = getattr(settings, "MAX_DAILY_PLANT_CAPACITY", 100)
    
    if current_cans_today + order_in.cans_count > MAX_DAILY_PLANT_CAPACITY:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Delivery capacity for this slot/day is full. Please choose a different delivery window."
        )

    # -------------------------------------------------------------
    # Rule 5: Create and Save Order
    # -------------------------------------------------------------
    db_order = Order(
        user_id=user_id,
        water_plant_id=nearest_plant.id,
        cans_count=order_in.cans_count,
        delivery_address=order_in.delivery_address,
        location=WKTElement(customer_point_wkt, srid=4326),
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