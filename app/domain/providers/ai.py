from abc import abstractmethod

from app.domain.providers.base import BaseProvider


class AIProvider(BaseProvider):

    @abstractmethod
    async def generate(self, prompt: str) -> str:
        """
        Generate a completion from the AI model.
        """
        ...