from fastapi import APIRouter

from app.api.v1.endpoints.providers import router as provider_router

api_router = APIRouter()

api_router.include_router(provider_router)