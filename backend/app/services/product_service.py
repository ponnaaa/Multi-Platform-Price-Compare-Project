from __future__ import annotations

import asyncio
from collections import defaultdict
from copy import deepcopy
from typing import Any

from app.db.repository import repository
from app.scrapers.registry import build_scrapers
from app.services.cache_service import get_cached, set_cache
from app.services.demo_service import get_demo_products


class ProductService:
    def __init__(self) -> None:
        self.scrapers = build_scrapers()

    async def featured_products(self) -> list[dict[str, Any]]:
        return await repository.featured_products()

    async def get_product(self, product_id: str) -> dict[str, Any] | None:
        return await repository.get_product(product_id)

    async def search(self, query: str) -> dict[str, Any]:
        query = query.strip()
        if not query:
            products = await self.featured_products()
            return {"query": query, "products": products, "source": "featured"}

        cached = get_cached(query)
        if cached:
            return {
                "query": query,
                "products": cached["products"][:8],
                "source": "cache",
            }

        try:
            scraped_batches = await asyncio.gather(
                *(scraper.search(query) for scraper in self.scrapers),
                return_exceptions=True,
            )

            grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
            for batch in scraped_batches:
                if isinstance(batch, Exception):
                    print("Scraper failed:", batch)
                    continue
                for item in batch:
                    grouped[item["id"]].append(item)

            all_products = await repository.all_products()
            catalog = {product["id"]: product for product in all_products}

            ranked_products: list[tuple[int, dict[str, Any]]] = []
            terms = [term for term in query.lower().split() if term]

            for product_id, offers_found in grouped.items():
                catalog_product = catalog.get(product_id)
                if catalog_product:
                    base_product = deepcopy(catalog_product)
                else:
                    base_product = self._build_external_product(product_id, offers_found)

                if not base_product:
                    continue

                offers = sorted(
                    [
                        {
                            "platform": row["platform"],
                            "price": row["price"],
                            "original_price": row.get("original_price", row["price"]),
                            "discount_percent": row.get("discount_percent", 0),
                            "delivery": row.get("delivery", "Check delivery"),
                            "buy_url": row.get("buy_url", "#"),
                        }
                        for row in offers_found
                    ],
                    key=lambda offer: offer["price"],
                )

                base_product["offers"] = offers
                best_offer = offers[0]
                base_product["best_platform"] = best_offer["platform"]
                base_product["best_price"] = best_offer["price"]
                base_product["max_savings"] = max(
                    offer["original_price"] - offer["price"] for offer in offers
                )

                if not base_product.get("history"):
                    base_product["history"] = self._synthetic_history(offers)
                if "reviews" not in base_product:
                    base_product["reviews"] = []

                haystack = (
                    f'{base_product["name"]} {base_product["brand"]} '
                    f'{base_product["category"]}'
                ).lower()
                score = sum(20 for term in terms if term in haystack)
                score += len(offers) * 5
                ranked_products.append((score, base_product))

                await repository.append_price_snapshot(base_product["id"], offers)

            if ranked_products:
                ranked = [
                    product
                    for _, product in sorted(
                        ranked_products,
                        key=lambda entry: entry[0],
                        reverse=True,
                    )
                ]
                ranked = ranked[:8]
                set_cache(query, ranked, source="live")
                await repository.save_search(query, len(ranked))
                return {"query": query, "products": ranked, "source": "live"}

        except Exception as e:
            print("Live search failed:", e)

        fallback = await repository.all_products()
        ranked = self._rank_catalog(query, fallback)
        if ranked:
            ranked = ranked[:8]
            set_cache(query, ranked, source="fallback")
            await repository.save_search(query, len(ranked))
            return {"query": query, "products": ranked, "source": "fallback"}

        demo = get_demo_products(query)
        set_cache(query, demo, source="demo")
        await repository.save_search(query, len(demo))
        return {"query": query, "products": demo, "source": "demo"}

    async def recommendations(self, product_id: str) -> list[dict[str, Any]]:
        target = await repository.get_product(product_id)
        if not target:
            return []
        catalog = await repository.all_products()
        scored: list[tuple[int, dict[str, Any]]] = []
        target_terms = set(
            f'{target["name"]} {target["brand"]} {target["category"]}'.lower().split()
        )
        for product in catalog:
            if product["id"] == product_id:
                continue
            product_terms = set(
                f'{product["name"]} {product["brand"]} {product["category"]}'.lower().split()
            )
            overlap = len(target_terms.intersection(product_terms))
            bonus = 5 if product["category"] == target["category"] else 0
            scored.append((overlap + bonus, product))
        return [item for _, item in sorted(scored, key=lambda entry: entry[0], reverse=True)[:4]]

    def _rank_catalog(self, query: str, catalog: list[dict[str, Any]]) -> list[dict[str, Any]]:
        terms = [term for term in query.lower().split() if term]

        def score(product: dict[str, Any]) -> int:
            haystack = f'{product["name"]} {product["brand"]} {product["category"]}'.lower()
            base_score = sum(10 for term in terms if term in haystack)
            if query.lower() in haystack:
                base_score += 25
            return base_score

        ranked = sorted(catalog, key=score, reverse=True)
        matched = [product for product in ranked if score(product) > 0]
        return matched or ranked

    def _build_external_product(
        self, product_id: str, offers_found: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        if not offers_found:
            return None
        primary = min(offers_found, key=lambda row: row["price"])
        name = primary.get("canonical_name") or primary.get("title") or "Search Result"
        return {
            "id": product_id,
            "name": name,
            "brand": primary.get("brand", "Unknown"),
            "category": primary.get("category", "Electronics"),
            "image": primary.get("image", ""),
            "rating": primary.get("rating", 0.0),
            "reviews_count": primary.get("reviews_count", 0),
            "history": [],
            "reviews": [],
        }

    def _synthetic_history(self, offers: list[dict[str, Any]]) -> list[dict[str, Any]]:
        dates = [
            "2026-03-21",
            "2026-03-24",
            "2026-03-27",
            "2026-03-30",
            "2026-04-02",
            "2026-04-05",
            "2026-04-08",
            "2026-04-11",
            "2026-04-14",
            "2026-04-18",
        ]
        history: list[dict[str, Any]] = []
        baseline = {offer["platform"].lower(): offer["price"] for offer in offers}
        for idx, day in enumerate(dates):
            row: dict[str, Any] = {"date": day}
            for platform, price in baseline.items():
                swing = ((idx % 4) - 2) * max(1, int(price * 0.01))
                row[platform] = max(1, price + swing)
            history.append(row)
        return history

    async def get_favorites(self, email: str) -> list[dict[str, Any]]:
        return await repository.get_favorites(email)

    async def add_favorite(self, email: str, product_id: str) -> dict[str, Any]:
        return await repository.add_favorite(email, product_id)

    async def remove_favorite(self, email: str, product_id: str) -> None:
        await repository.remove_favorite(email, product_id)

    async def get_alerts(self, email: str) -> list[dict[str, Any]]:
        return await repository.get_alerts(email)

    async def create_alert(self, email: str, product_id: str, target_price: int) -> dict[str, Any]:
        return await repository.create_alert(email, product_id, target_price)

    async def get_notifications(self, email: str) -> list[dict[str, Any]]:
        return await repository.get_notifications(email)