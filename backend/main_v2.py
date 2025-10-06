"""
NEXUS API - AI Email Operating System
Refactored with clean architecture and service layer pattern.
"""

import sys
from pathlib import Path
from contextlib import asynccontextmanager

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from src.core import get_logger, nexus_exception_handler, NexusException
from src.core.config import settings
from src.api import api_router

# Setup logging
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    Replaces deprecated @app.on_event decorators.
    """
    # Startup
    logger.info("=" * 60)
    logger.info("NEXUS API Starting...")
    logger.info(f"Debug Mode: {settings.DEBUG}")
    logger.info(f"Host: {settings.HOST}")
    logger.info(f"Port: {settings.PORT}")
    logger.info(f"Ollama Model: {settings.OLLAMA_MODEL}")
    logger.info(f"Log Level: {settings.LOG_LEVEL}")
    logger.info("=" * 60)
    
    yield
    
    # Shutdown
    logger.info("NEXUS API shutting down...")


# Create FastAPI app with lifespan
app = FastAPI(
    title="NEXUS API",
    description="AI Email Operating System - Production Ready",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handler
app.add_exception_handler(NexusException, nexus_exception_handler)

# Include API v1 router
app.include_router(api_router, prefix="/api")

# Health check endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "NEXUS API is running",
        "version": "2.0.0",
        "status": "operational",
        "debug_mode": settings.DEBUG
    }


@app.get("/health")
async def health_check():
    """Simple health check."""
    return {"status": "healthy"}


@app.get("/api/health")
async def api_health_check():
    """Detailed health check with service status."""
    from src.services import get_gmail_service, get_ai_service
    
    try:
        # Check Gmail auth
        gmail_service = get_gmail_service()
        gmail_status = "authenticated" if gmail_service.is_authenticated() else "not_authenticated"
        
        # Check AI service
        ai_service = get_ai_service()
        ai_health = ai_service.health_check()
        
        return {
            "status": "healthy",
            "services": {
                "gmail": gmail_status,
                "ai": ai_health.get("status", "unknown"),
                "api": "operational"
            },
            "version": "2.0.0"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "degraded",
            "error": str(e)
        }


if __name__ == "__main__":
    uvicorn.run(
        "main_v2:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
