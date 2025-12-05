# app/sales/crud.py
from app.sales import models, schemas
from sqlalchemy.orm import Session

def get_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Sale).offset(skip).limit(limit).all()

def create_sale(db: Session, sale: schemas.SaleCreate):
    db_sale = models.Sale(product_id=sale.product_id, quantity=sale.quantity, total_price=sale.total_price)
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale
