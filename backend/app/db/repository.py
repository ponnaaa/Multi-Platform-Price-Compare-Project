from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

from app.db.mongo import database
from app.models.demo_data import PRODUCTS


class Repository:
    def __init__(self) -> None:
        self._mongo_checked = False
        self._mongo_available = False
        self._users: dict[str, dict[str, Any]] = {}
        self._favorites: dict[str, list[str]] = {}
        self._alerts: dict[str, list[dict[str, Any]]] = {}
        self._notifications: dict[str, list[dict[str, Any]]] = {}
        self._products: list[dict[str, Any]] = deepcopy(PRODUCTS)

    async def is_mongo_available(self) -> bool:
        if self._mongo_checked:
            return self._mongo_available
        self._mongo_checked = True
        try:
            await database.command("ping")
            self._mongo_available = True
        except Exception:
            self._mongo_available = False
        return self._mongo_available

    async def seed_products_if_needed(self) -> None:
        if not await self.is_mongo_available():
            return
        count = await database.products.count_documents({})
        if count == 0:
            await database.products.insert_many(deepcopy(PRODUCTS))

    async def featured_products(self) -> list[dict[str, Any]]:
        if await self.is_mongo_available():
            await self.seed_products_if_needed()
            docs = await database.products.find({}, {"_id": 0}).limit(4).to_list(length=4)
            return docs
        return deepcopy(self._products[:4])

    async def all_products(self) -> list[dict[str, Any]]:
        if await self.is_mongo_available():
            await self.seed_products_if_needed()
            docs = await database.products.find({}, {"_id": 0}).to_list(length=500)
            return docs
        return deepcopy(self._products)

    async def get_product(self, product_id: str) -> dict[str, Any] | None:
        if await self.is_mongo_available():
            await self.seed_products_if_needed()
            return await database.products.find_one({"id": product_id}, {"_id": 0})
        for product in self._products:
            if product["id"] == product_id:
                return deepcopy(product)
        return None

    async def upsert_user(self, user: dict[str, Any]) -> dict[str, Any]:
        if await self.is_mongo_available():
            existing = await database.users.find_one({"email": user["email"]}, {"_id": 0})
            if existing:
                return existing
            payload = deepcopy(user)
            payload.setdefault("created_at", datetime.now(tz=timezone.utc).isoformat())
            await database.users.insert_one(payload)
            return payload
        self._users[user["email"]] = deepcopy(user)
        return deepcopy(user)

    async def get_user_by_email(self, email: str) -> dict[str, Any] | None:
        if await self.is_mongo_available():
            return await database.users.find_one({"email": email}, {"_id": 0})
        user = self._users.get(email)
        return deepcopy(user) if user else None

    async def get_favorites(self, email: str) -> list[dict[str, Any]]:
        ids: list[str]
        if await self.is_mongo_available():
            doc = await database.user_favorites.find_one({"email": email}, {"_id": 0}) or {"product_ids": []}
            ids = doc.get("product_ids", [])
            if not ids:
                return []
            return await database.products.find({"id": {"$in": ids}}, {"_id": 0}).to_list(length=100)
        ids = self._favorites.get(email, [])
        return [deepcopy(p) for p in self._products if p["id"] in ids]

    async def add_favorite(self, email: str, product_id: str) -> dict[str, Any]:
        if await self.is_mongo_available():
            await database.user_favorites.update_one(
                {"email": email},
                {"$addToSet": {"product_ids": product_id}, "$set": {"updated_at": datetime.now(tz=timezone.utc).isoformat()}},
                upsert=True,
            )
        else:
            self._favorites.setdefault(email, [])
            if product_id not in self._favorites[email]:
                self._favorites[email].append(product_id)
        product = await self.get_product(product_id)
        return product or {"id": product_id}

    async def remove_favorite(self, email: str, product_id: str) -> None:
        if await self.is_mongo_available():
            await database.user_favorites.update_one({"email": email}, {"$pull": {"product_ids": product_id}})
            return
        current = self._favorites.get(email, [])
        self._favorites[email] = [item for item in current if item != product_id]

    async def get_alerts(self, email: str) -> list[dict[str, Any]]:
        if await self.is_mongo_available():
            return await database.alerts.find({"email": email}, {"_id": 0}).to_list(length=100)
        return deepcopy(self._alerts.get(email, []))

    async def list_all_alerts(self) -> list[dict[str, Any]]:
        if await self.is_mongo_available():
            return await database.alerts.find({}, {"_id": 0}).to_list(length=1000)
        rows: list[dict[str, Any]] = []
        for alerts in self._alerts.values():
            rows.extend(deepcopy(alerts))
        return rows

    async def create_alert(self, email: str, product_id: str, target_price: int) -> dict[str, Any]:
        alert = {
            "id": f"alert-{email}-{product_id}-{target_price}",
            "email": email,
            "product_id": product_id,
            "target_price": target_price,
            "enabled": True,
            "created_at": datetime.now(tz=timezone.utc).isoformat(),
            "last_checked_at": None,
            "last_triggered_at": None,
        }
        if await self.is_mongo_available():
            await database.alerts.insert_one(alert)
            return alert
        self._alerts.setdefault(email, []).append(alert)
        return deepcopy(alert)

    async def update_alert_status(
        self,
        alert_id: str,
        *,
        last_checked_at: str | None = None,
        last_triggered_at: str | None = None,
        current_price: int | None = None,
    ) -> None:
        payload: dict[str, Any] = {}
        if last_checked_at is not None:
            payload["last_checked_at"] = last_checked_at
        if last_triggered_at is not None:
            payload["last_triggered_at"] = last_triggered_at
        if current_price is not None:
            payload["last_seen_price"] = current_price
        if not payload:
            return
        if await self.is_mongo_available():
            await database.alerts.update_one({"id": alert_id}, {"$set": payload})
            return
        for email, alerts in self._alerts.items():
            for idx, alert in enumerate(alerts):
                if alert["id"] == alert_id:
                    self._alerts[email][idx] = {**alert, **payload}
                    return

    async def save_notification(self, notification: dict[str, Any]) -> dict[str, Any]:
        if await self.is_mongo_available():
            await database.notifications.insert_one(notification)
            return notification
        email = notification["email"]
        self._notifications.setdefault(email, []).append(deepcopy(notification))
        return deepcopy(notification)

    async def get_notifications(self, email: str) -> list[dict[str, Any]]:
        if await self.is_mongo_available():
            return await database.notifications.find({"email": email}, {"_id": 0}).sort("created_at", -1).to_list(length=200)
        return deepcopy(list(reversed(self._notifications.get(email, []))))

    async def save_search(self, query: str, result_count: int) -> None:
        payload = {
            "query": query,
            "result_count": result_count,
            "created_at": datetime.now(tz=timezone.utc).isoformat(),
        }
        if await self.is_mongo_available():
            await database.searches.insert_one(payload)

    async def append_price_snapshot(self, product_id: str, offers: list[dict[str, Any]]) -> None:
        payload = {
            "product_id": product_id,
            "offers": offers,
            "created_at": datetime.now(tz=timezone.utc).isoformat(),
        }
        if await self.is_mongo_available():
            await database.price_snapshots.insert_one(payload)


repository = Repository()
