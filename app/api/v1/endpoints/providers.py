from fastapi import APIRouter

from app.core.enums import ProviderType
from app.core.registry import registry

router = APIRouter(prefix="/providers", tags=["Providers"])


@router.get("")
async def get_providers():
    return {
        "ai": [
            {
                "id": p.provider_id,
                "name": p.display_name,
            }
            for p in registry.get_all(ProviderType.AI)
        ],
        "jobs": [],
        "automation": [],
    }