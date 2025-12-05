# app/reports/models.py
from sqlalchemy import Column, Integer, String
from app.database import Base

class Report(Base):
    __tablename__ = 'reports'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
