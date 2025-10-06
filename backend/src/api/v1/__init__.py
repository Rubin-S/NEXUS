"""
API v1 router aggregation.
"""

from fastapi import APIRouter

from .endpoints import gmail, ai

api_router = APIRouter(prefix="/v1")

# Include all endpoint routers
api_router.include_router(gmail.router)
api_router.include_router(ai.router)
