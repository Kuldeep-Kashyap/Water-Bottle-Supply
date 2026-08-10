from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PlantCreate(BaseModel):
    name: str
    address: Optional[str] = None
    latitude: float
    longitude: float
    is_active: bool = True

class PlantResponse(BaseModel):
    id: int
    name: str
    address: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True  # Allows Pydantic to read SQLAlchemy ORM models