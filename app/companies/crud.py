from sqlalchemy.orm import Session
from . import models, schemas

def get_all(db: Session):
    return db.query(models.Company).all()

def get_by_id(db: Session, company_id: int):
    return db.query(models.Company).filter(models.Company.id == company_id).first()

def create(db: Session, data: schemas.CompanyCreate):
    new_company = models.Company(**data.dict())
    db.add(new_company)
    db.commit()
    db.refresh(new_company)
    return new_company

def update(db: Session, company_id: int, data: schemas.CompanyUpdate):
    company = get_by_id(db, company_id)
    if not company:
        return None
    
    for key, value in data.dict(exclude_unset=True).items():
        setattr(company, key, value)

    db.commit()
    db.refresh(company)
    return company

def delete(db: Session, company_id: int):
    company = get_by_id(db, company_id)
    if not company:
        return None
    db.delete(company)
    db.commit()
    return True
