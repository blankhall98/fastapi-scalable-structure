from fastapi import APIRouter
from app.api.v1.health import router as health_router

# Create API router for version 1
api_router = APIRouter(prefix="/v1")
api_router.include_router(health_router)