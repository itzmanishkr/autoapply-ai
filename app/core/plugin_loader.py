from app.core.logger import logger
from app.core.registry import registry

from app.infrastructure.providers.ai.openai_provider import OpenAIProvider
from app.infrastructure.providers.ai.gemini_provider import GeminiProvider


class PluginLoader:
    """
    Loads and registers all providers.
    """

    @staticmethod
    def load() -> None:
        providers = [
            OpenAIProvider(),
            GeminiProvider(),
        ]

        for provider in providers:
            registry.register(provider)
            logger.info(
                "Registered %s provider: %s",
                provider.provider_type.value,
                provider.display_name,
            )