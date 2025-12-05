from sqlalchemy.orm import Session
from app.users.models import User

def get_all_users(db: Session):
    return db.query(User).all()
