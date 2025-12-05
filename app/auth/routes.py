from fastapi import APIRouter, Depends, HTTPException
from app.auth.schemas import UserCreate, UserInDB
from app.auth.repository import create_user, get_user_by_email
from app.core.security import create_access_token, verify_password
from sqlalchemy.orm import Session
from app.database.connection import get_db

router = APIRouter()

@router.post("/register", response_model=UserInDB)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return create_user(db, user)

@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = get_user_by_email(db, user.email)
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(data={"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}
