from pydantic import BaseModel, constr

class UserCreate(BaseModel):
    name: str
    phone_number: constr(min_length=10, max_length=15) # Ensures valid phone lengths
    password: str

class UserLogin(BaseModel):
    phone_number: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    phone_number: str

    class Config:
        from_attributes = True  # Allows Pydantic to read SQLAlchemy models