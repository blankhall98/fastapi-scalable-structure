from fastapi import FastAPI
from app.core.logging import setup_logging
from app.core.config import config
from app.db.base import create_db_and_tables
from contextlib import asynccontextmanager

# Import API routers
from app.api.v1.router import api_router as v1_router

# Initialize logging
setup_logging()

# Lifespan event to handle startup and shutdown tasks
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()  
    yield

# Create FastAPI app instance
app = FastAPI(title=config.app_name,
               debug=config.debug,
               lifespan=lifespan)

# Include API routers
app.include_router(v1_router)