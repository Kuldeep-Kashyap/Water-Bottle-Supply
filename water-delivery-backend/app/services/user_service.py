from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash, verify_password

def create_user(db: Session, user_in: UserCreate) -> User:
    # 1. Check if user already exists
    existing_user = db.query(User).filter(User.phone_number == user_in.phone_number).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phone number already registered."
        )
    
    # 2. Hash password and save to DB
    hashed_password = get_password_hash(user_in.password)
    db_user = User(
        name=user_in.name,
        phone_number=user_in.phone_number,
        hashed_password=hashed_password,
        role=user_in.role # <-- Save the role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, phone_number: str, password: str) -> User:
    user = db.query(User).filter(User.phone_number == phone_number).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user