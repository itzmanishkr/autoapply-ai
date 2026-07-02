from abc import abstractmethod

from app.domain.providers.base import BaseProvider


class JobProvider(BaseProvider):

    @abstractmethod
    async def search_jobs(self, query: str):
        """
        Search jobs from the provider.
        """
        ...