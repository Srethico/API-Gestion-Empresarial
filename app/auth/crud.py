# app/auth/crud.py
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
import uuid

from app.users import models as user_models  # asume app/users/models.py tiene User
from app.auth import models as auth_models
from app.core.security import hash_password, create_refresh_token

def create_user(db: Session, username: str, email: str, password: str, role_names: Optional[List[str]] = None):
    hashed = hash_password(password)
    user = user_models.User(username=username, email=email, hashed_password=hashed, is_active=True)
    db.add(user)
    db.commit()
    db.refresh(user)

    # assign roles
    if role_names:
        roles = db.query(auth_models.Role).filter(auth_models.Role.name.in_(role_names)).all()
        user.roles = roles
        db.commit()
        db.refresh(user)
    return user

def get_user_by_email(db: Session, email: str):
    return db.query(user_models.User).filter(user_models.User.email == email).first()

def get_user_roles(db: Session, user: user_models.User) -> List[str]:
    return [r.name for r in user.roles]

def create_refresh_token_db(db: Session, user_id: int):
    token, expires_at = create_refresh_token()
    rt = auth_models.RefreshToken(token=token, user_id=user_id, expires_at=expires_at)
    db.add(rt)
    db.commit()
    db.refresh(rt)
    return rt

def revoke_refresh_token(db: Session, token_str: str):
    rt = db.query(auth_models.RefreshToken).filter(auth_models.RefreshToken.token == token_str).first()
    if rt:
        rt.revoked = True
        db.commit()
        db.refresh(rt)
        return True
    return False

def validate_refresh_token(db: Session, token_str: str, user_id: int):
    rt = db.query(auth_models.RefreshToken).filter(
        auth_models.RefreshToken.token == token_str,
        auth_models.RefreshToken.user_id == user_id,
        auth_models.RefreshToken.revoked == False
    ).first()
    if not rt:
        return None
    # optional: check expires_at
    if rt.expires_at and rt.expires_at < datetime.utcnow():
        return None
    return rt
