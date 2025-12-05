from sqlalchemy import Column, Integer, String, Boolean
from app.database.base import Base
from sqlalchemy import Column, Integer, String

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    address = Column(String)
    is_active = Column(Boolean, default=True)
