"""
HSE Lightweight FastAPI Application - Single EXE Bundle.
Serves REST API and static frontend dashboard.
Uses SQLite embedded database.
"""

import os
import sys
import webbrowser
import threading
import time
import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.config_light import settings
from app.database_light import engine, Base, create_tables, get_db, check_database_connection
from app.controllers.lightweight import router as lightweight_router

# Configure logging
logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL), format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="HSE Dashboard Lightweight - Single EXE",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Error handlers
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"error": "Validation Error", "detail": exc.errors()},
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error"},
    )


# Routes
@app.get("/", tags=["Root"])
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/api/docs",
    }


@app.get("/health", tags=["Health"])
async def health():
    return check_database_connection()


# Include lightweight API routes
app.include_router(lightweight_router)

# Serve static frontend dashboard
# Handle both dev mode and PyInstaller bundled mode
if getattr(sys, 'frozen', False):
    # Running as PyInstaller bundle
    bundle_dir = sys._MEIPASS
    frontend_dir = os.path.join(bundle_dir, "dashboard")
else:
    # Running in dev mode
    frontend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "dashboard")
frontend_dir = os.path.abspath(frontend_dir)

if os.path.isdir(frontend_dir):
    app.mount("/dashboard", StaticFiles(directory=frontend_dir, html=True), name="dashboard")

    @app.get("/ui", tags=["UI"])
    async def serve_ui():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
else:
    logger.warning(f"Frontend directory not found: {frontend_dir}")


@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    try:
        create_tables()
        logger.info("Database tables verified/created")
    except Exception as e:
        logger.warning(f"Could not create tables: {e}")
    logger.info(f"Database: {settings.DATABASE_URL}")


def open_browser(url: str, delay: float = 2.0):
    """Open default browser after delay."""
    time.sleep(delay)
    try:
        webbrowser.open(url)
        logger.info(f"Opened browser: {url}")
    except Exception as e:
        logger.warning(f"Could not open browser: {e}")


def start_server(host: str = "127.0.0.1", port: int = 8000, open_ui: bool = True):
    """Start the HSE Dashboard server."""
    import uvicorn

    if open_ui:
        t = threading.Thread(target=open_browser, args=(f"http://{host}:{port}/ui",), daemon=True)
        t.start()

    uvicorn.run(app, host=host, port=port, log_level=settings.LOG_LEVEL.lower())


if __name__ == "__main__":
    start_server()
