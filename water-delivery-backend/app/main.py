from fastapi import FastAPI
from app.api.v1.api_router import api_router
from app.core.config import settings

# --- ADD THESE 3 LINES ---
from app.db.database import engine
from app.db.base import Base
from app.models import user # Import your models so SQLAlchemy knows they exist

Base.metadata.create_all(bind=engine) # Creates the tables in the database
# -------------------------

app = FastAPI(title="Water Delivery Backend")

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "System Operational. EVs charged."}