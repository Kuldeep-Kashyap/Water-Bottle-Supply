from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from geoalchemy2 import Geometry # <-- New import
from app.db.base import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    water_plant_id = Column(Integer, ForeignKey("water_plants.id"), nullable=False)
    cans_count = Column(Integer, nullable=False)
    delivery_address = Column(String, nullable=False)
    
    # NEW: Store the exact GPS coordinates. SRID 4326 is the standard GPS coordinate system.
    location = Column(Geometry(geometry_type='POINT', srid=4326)) 
    
    status = Column(String, default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User")