from abc import ABC, abstractmethod

from app.core.registry import ProviderRegistry


class Plugin(ABC):
    """
    Base class for all plugins.
    """

    @abstractmethod
    def register(self, registry: ProviderRegistry) -> None:
        """
        Register providers with the registry.
        """
        ...