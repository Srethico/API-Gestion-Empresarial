# app/sales/routes.py
from fastapi import APIRouter
from app.sales import schemas, crud  # Asegúrate de que estas importaciones existan y sean correctas

router = APIRouter()

@router.get("/")
def read_sales():
    # Aquí puedes acceder a la base de datos o devolver las ventas de alguna forma
    return {"message": "List of sales"}

@router.post("/")
def create_sale(sale: schemas.SaleCreate):
    # Aquí puedes procesar la creación de una venta
    return {"message": f"Sale {sale.id} created successfully"}
