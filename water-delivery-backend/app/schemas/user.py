from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: str
    phone_number: str = Field(..., min_length=10, max_length=15)
    password: str = Field(..., min_length=6)
    role: str = "customer"

class UserLogin(BaseModel):
    phone_number: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    phone_number: str
    role: str

    class Config:
        from_attributes = True