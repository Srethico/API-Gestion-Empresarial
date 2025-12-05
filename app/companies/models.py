from sqlalchemy import Column, Integer, String, Boolean
from app.database.base import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True, index=True)
    nit = Column(String, nullable=False, unique=True)
    address = Column(String)
    phone = Column(String)
    email = Column(String, index=True)
    is_active = Column(Boolean, default=True)
