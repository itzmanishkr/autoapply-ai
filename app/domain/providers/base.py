from abc import ABC
from abc import abstractmethod

from app.core.enums import ProviderType


class BaseProvider(ABC):
    """
    Base class for every provider.
    """

    @property
    @abstractmethod
    def provider_id(self) -> str:
        ...

    @property
    @abstractmethod
    def display_name(self) -> str:
        ...

    @property
    @abstractmethod
    def provider_type(self) -> ProviderType:
        ...