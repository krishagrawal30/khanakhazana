
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database import get_db
from app.routes.menu import router as menu_router

app = FastAPI(
    title="KhanaKhazana API",
    description="Backend for KhanaKhazana food ordering platform",
    version="1.0.0"
)

# Register menu routes
app.include_router(menu_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to KhanaKhazana API!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "message": "PostgreSQL connected successfully!"
    }
