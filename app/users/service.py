from sqlalchemy.orm import Session
from app.users.repository import get_all_users

def list_users_service(db: Session):
    return get_all_users(db)
