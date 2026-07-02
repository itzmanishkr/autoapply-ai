from abc import abstractmethod

from app.domain.providers.base import BaseProvider


class AutomationProvider(BaseProvider):

    @abstractmethod
    async def apply(self, job_id: str):
        """
        Apply to a job.
        """
        ...