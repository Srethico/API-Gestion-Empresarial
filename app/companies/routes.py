from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.session import get_db
from . import crud, schemas

router = APIRouter(prefix="/companies", tags=["Companies"])

@router.get("/", response_model=list[schemas.Company])
def list_companies(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.post("/", response_model=schemas.Company)
def create_company(data: schemas.CompanyCreate, db: Session = Depends(get_db)):
    return crud.create(db, data)

@router.get("/{company_id}", response_model=schemas.Company)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = crud.get_by_id(db, company_id)
    if not company:
        raise HTTPException(404, "Company not found")
    return company

@router.put("/{company_id}", response_model=schemas.Company)
def update_company(company_id: int, data: schemas.CompanyUpdate, db: Session = Depends(get_db)):
    updated = crud.update(db, company_id, data)
    if not updated:
        raise HTTPException(404, "Company not found")
    return updated

@router.delete("/{company_id}")
def delete_company(company_id: int, db: Session = Depends(get_db)):
    result = crud.delete(db, company_id)
    if not result:
        raise HTTPException(404, "Company not found")
    return {"message": "Company deleted successfully"}
