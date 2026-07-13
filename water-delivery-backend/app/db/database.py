from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Using SQLite for instant local development inside Docker
SQLALCHEMY_DATABASE_URL = "sqlite:////app/water_delivery.db"

# connect_args is only needed for SQLite to prevent threading errors in FastAPI
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)