"""
FastAPI application entry point.
Main application setup and configuration.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings, validate_settings
from app.core.logger import setup_logger
from app.api.routes import router
from app.rag.ingest import ingestion_pipeline

logger = setup_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler.
    Runs startup and shutdown logic.
    """
    # Startup
    logger.info("=" * 60)
    logger.info(f"Starting {settings.APP_NAME}")
    logger.info(f"Environment: {settings.APP_ENV}")
    logger.info("=" * 60)
    
    # Validate configuration
    try:
        validate_settings()
        logger.info("Configuration validated successfully")
    except Exception as e:
        logger.error(f"Configuration validation failed: {str(e)}")
        raise
    
    # Skip vector store initialization at startup for faster boot
    # Documents will be ingested on-demand via /api/v1/ingest endpoint
    logger.info("Vector store initialization skipped - use /api/v1/ingest to load documents")
    
    logger.info(f"{settings.APP_NAME} started successfully")
    logger.info(f"Listening on {settings.APP_HOST}:{settings.APP_PORT}")
    
    yield
    
    # Shutdown
    logger.info(f"Shutting down {settings.APP_NAME}")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Knowledge Assistant with RAG and Agentic Workflows",
    version="1.0.0",
    lifespan=lifespan
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(router, prefix="/api/v1")


# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "app": settings.APP_NAME,
        "version": "1.0.0",
        "environment": settings.APP_ENV,
        "status": "running",
        "docs": "/docs",
        "endpoints": {
            "health": "/api/v1/health",
            "ask": "/api/v1/ask",
            "ingest": "/api/v1/ingest",
            "calculator": "/api/v1/tool/calculate",
            "system_status": "/api/v1/tool/system-status"
        }
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.APP_ENV == "development",
        log_level=settings.LOG_LEVEL.lower()
    )
