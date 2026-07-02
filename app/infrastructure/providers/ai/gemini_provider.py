from app.core.enums import ProviderType
from app.domain.providers.ai import AIProvider


class GeminiProvider(AIProvider):

    @property
    def provider_id(self) -> str:
        return "gemini"

    @property
    def display_name(self) -> str:
        return "Google Gemini"

    @property
    def provider_type(self) -> ProviderType:
        return ProviderType.AI

    async def generate(self, prompt: str) -> str:
        return "Not implemented"