from fastapi import FastAPI
from app.api.v1.api_router import api_router
from app.core.config import settings
from app.db.database import engine
from app.db.base import Base

# Import all models here so SQLAlchemy knows to create them
from app.models import user, order, plant # <-- Add 'order' here

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Water Delivery Backend")
app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "System Operational. EVs charged."}