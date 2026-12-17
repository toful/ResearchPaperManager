# backend/app/database/__init__.py

from .connection import (
    DATABASE_URL,
    engine,
    SessionLocal,
    get_db,
)

from backend.app.models import Base