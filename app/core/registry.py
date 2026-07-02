from collections import defaultdict
from typing import Dict

from app.core.enums import ProviderType
from app.domain.providers.base import BaseProvider


class ProviderRegistry:
    """
    Central registry for all providers.
    """

    def __init__(self):
        self._providers: Dict[ProviderType, Dict[str, BaseProvider]] = defaultdict(dict)

    def register(self, provider: BaseProvider) -> None:
        """
        Register a provider.
        """
        self._providers[provider.provider_type][provider.provider_id] = provider

    def get_provider(
        self,
        provider_type: ProviderType,
        provider_id: str,
    ) -> BaseProvider | None:
        """
        Return a provider by type and id.
        """
        return self._providers[provider_type].get(provider_id)

    def get_all(
        self,
        provider_type: ProviderType,
    ) -> list[BaseProvider]:
        """
        Return all providers of a type.
        """
        return list(self._providers[provider_type].values())


registry = ProviderRegistry()