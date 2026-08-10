from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from geoalchemy2 import Geometry

from app.db.base import Base  # Adjust import if your Base is defined in app.db.database

class WaterPlant(Base):
    __tablename__ = "water_plants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    address = Column(String, nullable=True)
    
    # PostGIS Point geometry for longitude and latitude (SRID 4326)
    location = Column(Geometry("POINT", srid=4326), nullable=False)
    
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())