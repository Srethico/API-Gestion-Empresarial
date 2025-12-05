# app/reports/routes.py
from fastapi import APIRouter
from app.reports import schemas, crud  # Asegúrate de que estas importaciones sean correctas

router = APIRouter()

@router.get("/")
def get_reports():
    # Aquí puedes devolver los informes de alguna forma
    return {"message": "List of reports"}

@router.post("/")
def create_report(report: schemas.ReportCreate):
    # Aquí puedes procesar la creación de un informe
    return {"message": f"Report {report.name} created successfully"}
