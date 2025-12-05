from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Asegurar que PostgreSQL use el driver correcto
DATABASE_URL = settings.DATABASE_URL.replace(
    "postgresql://", "postgresql+psycopg2://"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,       # Evita conexiones caídas
    pool_size=10,             # Tamaño normal para apps pequeñas/medias
    max_overflow=20           # Conexiones extra si hay carga
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
