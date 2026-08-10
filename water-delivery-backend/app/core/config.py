import os

class Settings:
    PROJECT_NAME: str = "Water Delivery API"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "YOUR_SUPER_SECRET_KEY_CHANGE_THIS")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 
    # Read from environment, default to localhost for local terminal testing
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:supersecretpassword@host.docker.internal:5432/water_delivery")
    WAREHOUSE_LAT: float = 28.5355
    WAREHOUSE_LON: float = 77.3910
    MAX_DELIVERY_RADIUS_METERS: int = 4000 # 4KM

settings = Settings()