from fastapi import FastAPI
from app.core.logging import setup_logging
from app.core.config import config

# Import API routers
from app.api.v1.router import api_router as v1_router

# Initialize logging
setup_logging()

# Create FastAPI app instance
app = FastAPI(title=config.app_name, debug=config.debug)

# Include API routers
app.include_router(v1_router)