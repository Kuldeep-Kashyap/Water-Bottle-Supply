from sqlalchemy.orm import Session
from geoalchemy2.elements import WKTElement
from typing import List

from app.models.plant import WaterPlant
from app.schemas.plant import PlantCreate

def create_water_plant(db: Session, plant_in: PlantCreate) -> WaterPlant:
    """
    Handles the database logic for creating a new water plant, 
    including formatting the PostGIS spatial point.
    """
    point_wkt = f"POINT({plant_in.longitude} {plant_in.latitude})"
    
    db_plant = WaterPlant(
        name=plant_in.name,
        address=plant_in.address,
        location=WKTElement(point_wkt, srid=4326),
        is_active=plant_in.is_active
    )
    
    db.add(db_plant)
    db.commit()
    db.refresh(db_plant)
    
    return db_plant

def get_active_plants(db: Session) -> List[WaterPlant]:
    """
    Retrieves all active water plants from the database.
    """
    return db.query(WaterPlant).filter(WaterPlant.is_active == True).all()