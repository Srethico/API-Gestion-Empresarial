from sqlalchemy.orm import Session
from . import models, schemas

def get_all(db: Session):
    return db.query(models.Supplier).all()

def get_by_id(db: Session, supplier_id: int):
    return db.query(models.Supplier).filter(models.Supplier.id == supplier_id).first()

def create(db: Session, supplier: schemas.SupplierCreate):
    new_supplier = models.Supplier(**supplier.dict())
    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)
    return new_supplier

def update(db: Session, supplier_id: int, supplier: schemas.SupplierUpdate):
    db_supplier = get_by_id(db, supplier_id)
    if not db_supplier:
        return None
    for key, value in supplier.dict(exclude_unset=True).items():
        setattr(db_supplier, key, value)
    db.commit()
    db.refresh(db_supplier)
    return db_supplier

def delete(db: Session, supplier_id: int):
    supplier = get_by_id(db, supplier_id)
    if not supplier:
        return None
    db.delete(supplier)
    db.commit()
    return True
