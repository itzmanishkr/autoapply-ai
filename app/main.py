from fastapi import FastAPI

from app.core.config import settings
from app.core.logger import logger
from app.core.registry import registry
from app.core.enums import ProviderType
from app.core.plugin_loader import PluginLoader
from app.api.v1.router import api_router

# from app.infrastructure.providers.ai.openai_provider import OpenAIProvider
# from app.infrastructure.providers.ai.gemini_provider import GeminiProvider



app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)
app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
async def startup():

    # registry.register(OpenAIProvider())
    # registry.register(GeminiProvider())

    # logger.info("=" * 50)
    # logger.info("%s", settings.APP_NAME)
    # logger.info("Loaded AI Providers:")

    # for provider in registry.get_all(provider_type="ai"):
    #     logger.info("✔ %s", provider.display_name)
    
    # for provider in registry.get_all(ProviderType.AI):
    #     logger.info("✔ %s", provider.display_name)

    # logger.info("=" * 50)
    logger.info("=" * 50)
    logger.info(settings.APP_NAME)
    logger.info("Version: %s", settings.APP_VERSION)

    # PluginLoader.load()
    logger.info("Calling PluginLoader...")
    PluginLoader.load()
    logger.info("PluginLoader finished.")

    logger.info("=" * 50)


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
    
    
    # OK