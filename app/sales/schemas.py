# app/sales/schemas.py
from pydantic import BaseModel
from typing import Optional

class SaleBase(BaseModel):
    product_id: int
    quantity: int
    total_price: float

class SaleCreate(SaleBase):
    pass

class Sale(SaleBase):
    id: int

    model_config = {
    "from_attributes": True
}