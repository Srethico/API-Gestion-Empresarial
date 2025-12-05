# app/reports/crud.py
from app.reports import models, schemas
from sqlalchemy.orm import Session

def get_reports(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Report).offset(skip).limit(limit).all()

def create_report(db: Session, report: schemas.ReportCreate):
    db_report = models.Report(name=report.name, description=report.description)
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report
