# app/sales/models.py
from sqlalchemy import Column, Integer, Float
from app.database import Base

class Sale(Base):
    __tablename__ = 'sales'

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer)
    quantity = Column(Integer)
    total_price = Column(Float)
