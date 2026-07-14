from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    cans_count = Column(Integer, nullable=False) # Number of 20L cans
    delivery_address = Column(String, nullable=False)
    status = Column(String, default="pending") # e.g., pending, out_for_delivery, delivered
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # This creates a virtual link to the User table
    user = relationship("User")