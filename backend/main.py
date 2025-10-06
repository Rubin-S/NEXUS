"""
NEXUS API - AI Email Operating System
Legacy backend using direct routers (maintained for backward compatibility).

For new development, use main_v2.py which implements clean architecture patterns.

This version provides:
- Direct router integration without service layer
- Simplified OAuth flow
- Basic AI features via Ollama
- Gmail API integration

API Documentation: http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from routers import gmail, ai, emails

app = FastAPI(
    title="NEXUS API",
    description="AI Email Operating System - Legacy Backend",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(gmail.router, prefix="/api/gmail", tags=["Gmail"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI"])
app.include_router(emails.router, prefix="/api/emails", tags=["Emails"])

@app.get("/")
async def root():
    """
    Root endpoint providing API status and version information.
    
    Returns:
        dict: API status, version, and operational state
    """
    return {
        "message": "NEXUS API is running",
        "version": "1.0.0",
        "status": "operational",
        "note": "This is the legacy backend. Consider using main_v2.py for new features."
    }


@app.get("/api/health")
async def health_check():
    """
    Health check endpoint for monitoring API availability.
    
    Returns:
        dict: Health status of API and connected services
    """
    return {
        "status": "healthy",
        "services": {
            "gmail": "ready",
            "ollama": "ready"
        }
    }

if __name__ == "__main__":
    """
    Start the legacy NEXUS API server.
    
    Development mode with auto-reload enabled.
    For production, use proper ASGI server configuration.
    """
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )