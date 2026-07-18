from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException, status
from geoalchemy2.elements import WKTElement

from app.models.order import Order
from app.models.plant import WaterPlant
from app.schemas.order import OrderCreate
from app.core.config import settings

def create_order(db: Session, user_id: int, order_in: OrderCreate) -> Order:
    # 1. Customer Point
    customer_point_wkt = f"POINT({order_in.longitude} {order_in.latitude})"
    customer_geom = func.ST_GeomFromText(customer_point_wkt, 4326)

    # 2. Find the Nearest Active Water Plant
    distance_col = func.ST_DistanceSphere(WaterPlant.location, customer_geom).label("distance")
    
    nearest_plant_info = (
        db.query(WaterPlant, distance_col)
        .filter(WaterPlant.is_active == True)
        .order_by(distance_col) # Sort by shortest distance
        .first()                # Grab the closest one
    )

    if not nearest_plant_info:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="No active water plants are currently in the system."
        )

    nearest_plant, distance_in_meters = nearest_plant_info

    # 3. Enforce the 4KM Business Rule against the *nearest* plant
    if distance_in_meters > settings.MAX_DELIVERY_RADIUS_METERS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sorry, our nearest plant ({nearest_plant.name}) is {int(distance_in_meters)} meters away. We only deliver within 4000 meters."
        )

    # 4. If within 4KM, save the order and assign it to that specific plant
    db_order = Order(
        user_id=user_id,
        water_plant_id=nearest_plant.id, # <-- Route to the nearest warehouse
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