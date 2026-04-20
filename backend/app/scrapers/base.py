from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any
from urllib.parse import quote_plus

from app.core.config import settings


class BaseScraper(ABC):
    platform: str

    def __init__(self, platform: str) -> None:
        self.platform = platform

    @property
    def search_url_template(self) -> str:
        return settings.platform_base_urls.get(self.platform.lower(), "")

    def build_search_url(self, query: str) -> str:
        if not self.search_url_template:
            return ""
        return self.search_url_template.format(query=quote_plus(query))

    @abstractmethod
    async def search(self, query: str) -> list[dict[str, Any]]:
        raise NotImplementedError
