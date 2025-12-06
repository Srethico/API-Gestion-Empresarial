# app/auth/routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.auth import crud as auth_crud
from app.auth import schemas
from app.core.security import verify_password, create_access_token
from app.users import models as user_models

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=schemas.UserOut)
def register(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = auth_crud.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    # Default role: "user"
    user = auth_crud.create_user(db, payload.username, payload.email, payload.password, role_names=["user"])
    roles = auth_crud.get_user_roles(db, user)
    return user

@router.post("/login", response_model=schemas.Token)
def login(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    user = auth_crud.get_user_by_email(db, payload.email)
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    roles = auth_crud.get_user_roles(db, user)
    access_token = create_access_token(user.id, roles)
    rt = auth_crud.create_refresh_token_db(db, user.id)
    return {"access_token": access_token, "token_type": "bearer", "expires_in": 60 * 60 * 24 * 7}

@router.post("/refresh", response_model=schemas.Token)
def refresh_token(req: schemas.RefreshRequest, db: Session = Depends(get_db)):
    # decode refresh token to extract user id if you encoded it, otherwise you might need to map via DB
    try:
        from app.core.security import decode_token
        payload = decode_token(req.refresh_token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    # If your refresh token doesn't contain user info, use db lookup
    # For simplicity: get refresh record and user
    rt = auth_crud.validate_refresh_token(db, req.refresh_token, user_id=None)  # if stored with user_id use it
    if not rt:
        raise HTTPException(status_code=401, detail="Refresh token revoked or expired")
    user = db.query(user_models.User).filter(user_models.User.id == rt.user_id).first()
    roles = auth_crud.get_user_roles(db, user)
    new_access = create_access_token(user.id, roles)
    # Optionally rotate refresh token: revoke old and create new
    auth_crud.revoke_refresh_token(db, req.refresh_token)
    auth_crud.create_refresh_token_db(db, user.id)
    return {"access_token": new_access, "token_type": "bearer", "expires_in": 60 * 60 * 24 * 7}

@router.post("/logout")
def logout(req: schemas.RefreshRequest, db: Session = Depends(get_db)):
    ok = auth_crud.revoke_refresh_token(db, req.refresh_token)
    if not ok:
        raise HTTPException(status_code=400, detail="Refresh token not found")
    return {"message": "Logged out"}
