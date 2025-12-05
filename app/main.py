from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.users.routes import router as users_router
from app.companies.routes import router as companies_router
from app.products.routes import router as products_router
from app.sales.routes import router as sales_router
from app.suppliers.routes import router as suppliers_router
from app.reports.routes import router as reports_router
from app.clients.router import router as clients_router
from app.database.session import get_db

app = FastAPI()
# Para Permitir CORS para el dominio de desarrollo de React
origins = [
    "http://localhost:3000", # Dominio de desarrollo de React
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Ruta base simple
@app.get("/")
def read_root():
    return {"message": "Welcome to the API"}

# Incluir otras rutas
app.include_router(clients_router, prefix="/clients", tags=["Clients"])

app.include_router(clients_router)
app.include_router(companies_router)
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(companies_router, prefix="/companies", tags=["companies"])
app.include_router(products_router, prefix="/products", tags=["products"])
app.include_router(sales_router, prefix="/sales", tags=["sales"])
app.include_router(suppliers_router, prefix="/suppliers", tags=["suppliers"])
app.include_router(reports_router, prefix="/reports", tags=["reports"])