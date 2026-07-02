# from app.core.enums import ProviderType
# from app.domain.providers.ai import AIProvider


# class OpenAIProvider(AIProvider):

#     @property
#     def provider_id(self) -> str:
#         return "openai"

#     @property
#     def display_name(self) -> str:
#         return "OpenAI"

#     @property
#     def provider_type(self) -> ProviderType:
#         return ProviderType.AI

#     async def generate(self, prompt: str) -> str:
#         return "Not implemented"

from app.core.registry import ProviderRegistry
from app.domain.providers.plugin import Plugin
from app.infrastructure.providers.ai.openai_provider import OpenAIProvider


class OpenAIPlugin(Plugin):
    def register(self, registry: ProviderRegistry) -> None:
        registry.register(OpenAIProvider())