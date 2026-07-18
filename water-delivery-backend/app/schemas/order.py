from pydantic import BaseModel, Field
from datetime import datetime

class OrderCreate(BaseModel):
    cans_count: int = Field(..., gt=0)
    delivery_address: str
    latitude: float = Field(..., description="GPS Latitude")
    longitude: float = Field(..., description="GPS Longitude")

class OrderResponse(BaseModel):
    id: int
    user_id: int
    cans_count: int
    delivery_address: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class OrderStatusUpdate(BaseModel):
    status: str = Field(..., description="E.g., pending, out_for_delivery, delivered, cancelled")