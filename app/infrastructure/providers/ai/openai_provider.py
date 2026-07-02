from app.core.enums import ProviderType
from app.domain.providers.ai import AIProvider


class OpenAIProvider(AIProvider):

    @property
    def provider_id(self) -> str:
        return "openai"

    @property
    def display_name(self) -> str:
        return "OpenAI"

    @property
    def provider_type(self) -> ProviderType:
        return ProviderType.AI

    async def generate(self, prompt: str) -> str:
        return "Not implemented"