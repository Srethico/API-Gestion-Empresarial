from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers
from app.auth.routes import router as auth_router
from app.users.routes import router as users_router
from app.companies.routes import router as companies_router
from app.products.routes import router as products_router
from app.sales.routes import router as sales_router
from app.suppliers.routes import router as suppliers_router
from app.reports.routes import router as reports_router
from app.clients.router import router as clients_router
from app.rbac.routes import router as rbac_router

# Middlewares
from app.middleware.rbac import RBACMiddleware
from app.middleware.logging import LoggingMiddleware
from app.middleware.rate_limit import RateLimitMiddleware



def create_app():
    app = FastAPI(
        title="API de Gestión Empresarial",
        version="1.0.0",
        description="Sistema modular para empresas: clientes, ventas, productos, reportes y más.",
        docs_url="/docs",
        redoc_url="/redoc"
    )

    # -----------------------------------------------------
    # 🔥 1. MIDDLEWARES DEL SISTEMA
    # -----------------------------------------------------

    app.add_middleware(LoggingMiddleware)
    app.add_middleware(RateLimitMiddleware)

    # Validamos rutas protegidas para evitar errores tontos
    protected_routes = {
        ("/clients", "POST"): "admin",
        ("/suppliers", "DELETE"): "admin"
    }

    app.add_middleware(
        RBACMiddleware,
        protected_routes=protected_routes,
    )

    # -----------------------------------------------------
    # 🔥 2. CORS PARA INTEGRACIÓN CON FRONTEND
    # -----------------------------------------------------
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # -----------------------------------------------------
    # 🔥 3. RUTA DE PRUEBA
    # -----------------------------------------------------
    @app.get("/", include_in_schema=False)
    def root():
        return {"message": "Welcome to the API"}

    # -----------------------------------------------------
    # 🔥 4. REGISTRO DE ROUTERS MODULARES
    # -----------------------------------------------------
    app.include_router(auth_router, prefix="/auth", tags=["auth"])
    app.include_router(users_router, prefix="/users", tags=["users"])
    app.include_router(companies_router, prefix="/companies", tags=["companies"])
    app.include_router(products_router, prefix="/products", tags=["products"])
    app.include_router(sales_router, prefix="/sales", tags=["sales"])
    app.include_router(suppliers_router, prefix="/suppliers", tags=["suppliers"])
    app.include_router(reports_router, prefix="/reports", tags=["reports"])
    app.include_router(clients_router, prefix="/clients", tags=["clients"])
    app.include_router(rbac_router, prefix="/rbac", tags=["rbac"])

    return app


# Instancia usada por Uvicorn
app = create_app()
