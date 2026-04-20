from __future__ import annotations

from copy import deepcopy
from typing import Any

from app.models.demo_data import PRODUCTS
from app.scrapers.base import BaseScraper


class DemoPlatformScraper(BaseScraper):
    def __init__(self, platform: str) -> None:
        self.platform = platform

    async def search(self, query: str) -> list[dict[str, Any]]:
        normalized = query.lower().strip()
        terms = [term for term in normalized.split() if term]
        results: list[dict[str, Any]] = []
        for product in PRODUCTS:
            haystack = f'{product["name"]} {product["brand"]} {product["category"]}'.lower()
            if terms and not all(term in haystack for term in terms[:1]):
                continue
            matching_offer = next((offer for offer in product["offers"] if offer["platform"].lower() == self.platform.lower()), None)
            if not matching_offer:
                continue
            row = {
                "id": product["id"],
                "canonical_name": product["name"],
                "brand": product["brand"],
                "category": product["category"],
                "image": product["image"],
                "platform": matching_offer["platform"],
                "price": matching_offer["price"],
                "original_price": matching_offer["original_price"],
                "discount_percent": matching_offer["discount_percent"],
                "delivery": matching_offer["delivery"],
                "buy_url": matching_offer["buy_url"],
                "rating": product["rating"],
                "reviews_count": product["reviews_count"],
            }
            results.append(deepcopy(row))
        return results
