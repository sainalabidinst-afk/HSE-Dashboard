"""
HSE Lightweight Database - SQLite embedded.
Single file database, no PostgreSQL installation required.
"""

from sqlalchemy import create_engine, inspect
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from typing import Generator
import os
import sys

from app.config_light import settings

# SQLite database file - next to the exe (not inside read-only _MEIPASS)
if getattr(sys, 'frozen', False):
    # Running as PyInstaller bundle - put db next to the executable
    exe_dir = os.path.dirname(sys.executable)
    db_path = os.path.join(exe_dir, "hse_dashboard.db")
else:
    # Running in dev mode
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hse_dashboard.db")
db_path = os.path.abspath(db_path)

engine = create_engine(
    f"sqlite:///{db_path}",
    echo=settings.DATABASE_ECHO,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """Create all tables registered with Base."""
    Base.metadata.create_all(bind=engine)


def get_db_path() -> str:
    return db_path


def check_database_connection() -> dict:
    try:
        with engine.connect() as conn:
            conn.execute("SELECT 1")
        return {"status": "healthy", "database": "connected", "path": db_path}
    except Exception as e:
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}
