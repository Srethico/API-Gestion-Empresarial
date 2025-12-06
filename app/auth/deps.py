# app/auth/deps.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError
from typing import List

from app.database.session import get_db
from app.core.security import decode_token
from app.auth import crud as auth_crud
from app.users import models as user_models

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> user_models.User:
    try:
        payload = decode_token(token)
        user_id = int(payload.get("sub"))
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")

    user = db.query(user_models.User).filter(user_models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

def require_role(role_name: str):
    def role_checker(user: user_models.User = Depends(get_current_user)):
        user_roles = [r.name for r in user.roles]
        if role_name not in user_roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role")
        return user
    return role_checker

def require_permission(permission_name: str):
    def perm_checker(user: user_models.User = Depends(get_current_user)):
        user_perms = set()
        for r in user.roles:
            for p in r.permissions:
                user_perms.add(p.name)
        if permission_name not in user_perms:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permission")
        return user
    return perm_checker
