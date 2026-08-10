from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.api.dependencies import get_db
from app.schemas.plant import PlantCreate, PlantResponse
from app.services import plant_service

router = APIRouter()

@router.post("/", response_model=PlantResponse, status_code=status.HTTP_201_CREATED)
def create_plant(plant_in: PlantCreate, db: Session = Depends(get_db)):
    """
    Create a new water plant (micro-hub) in the database.
    """
    return plant_service.create_water_plant(db=db, plant_in=plant_in)

@router.get("/", response_model=List[PlantResponse])
def list_active_plants(db: Session = Depends(get_db)):
    """
    Retrieve a list of all currently active water plants/micro-hubs.
    """
    return plant_service.get_active_plants(db=db)