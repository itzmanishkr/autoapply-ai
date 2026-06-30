from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import logger

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


@app.on_event("startup")
async def startup():

    logger.info("=" * 50)
    logger.info("%s", settings.APP_NAME)
    logger.info("Environment : %s", settings.ENV)
    logger.info("Version     : %s", settings.APP_VERSION)
    logger.info("=" * 50)


@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }