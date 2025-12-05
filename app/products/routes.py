# app/products/routes.py
from fastapi import APIRouter
from app.products import schemas, crud  # Asegúrate de que estas importaciones sean correctas

router = APIRouter()

@router.get("/")
def read_products():
    # Aquí puedes acceder a la base de datos o devolver productos de alguna forma
    return {"message": "List of products"}

@router.post("/")
def create_product(product: schemas.ProductCreate):
    # Aquí puedes procesar la creación de un producto
    return {"message": f"Product {product.name} created successfully"}
