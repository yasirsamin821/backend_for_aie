from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.config.settings import settings
from app.database import get_db
from app.routers import users


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Session-Based AI Chat Platform",
    debug=settings.DEBUG
)

app.include_router(users.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to ChatCore API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/db-health")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "database": "connected",
            "status": "healthy"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )