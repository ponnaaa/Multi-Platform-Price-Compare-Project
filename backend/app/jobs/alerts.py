from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.core.config import settings
from app.db.repository import repository

logger = logging.getLogger(__name__)
_scheduler: AsyncIOScheduler | None = None


async def evaluate_alerts() -> list[dict[str, Any]]:
    alerts = await repository.list_all_alerts()
    triggered: list[dict[str, Any]] = []
    now = datetime.now(tz=timezone.utc).isoformat()

    for alert in alerts:
        if not alert.get("enabled", True):
            continue
        product = await repository.get_product(alert["product_id"])
        if not product:
            await repository.update_alert_status(alert["id"], last_checked_at=now)
            continue

        best_price = product.get("best_price")
        if not best_price:
            offers = product.get("offers", [])
            if offers:
                best_price = min(offer.get("price", 0) for offer in offers if offer.get("price"))
        await repository.update_alert_status(alert["id"], last_checked_at=now, current_price=best_price)

        if best_price and best_price <= int(alert["target_price"]):
            notification = {
                "id": f"notif-{alert['id']}-{int(datetime.now().timestamp())}",
                "email": alert["email"],
                "product_id": alert["product_id"],
                "alert_id": alert["id"],
                "message": f"Price dropped to ₹{best_price} for {product.get('name', 'your tracked product')}",
                "created_at": now,
                "type": "price_drop",
            }
            await repository.save_notification(notification)
            await repository.update_alert_status(alert["id"], last_triggered_at=now, current_price=best_price)
            triggered.append(notification)

    if triggered:
        logger.info("Triggered %s alert notifications", len(triggered))
    return triggered


def start_scheduler() -> None:
    global _scheduler
    if _scheduler is not None or not settings.scheduler_enabled:
        return
    _scheduler = AsyncIOScheduler(timezone="UTC")
    _scheduler.add_job(evaluate_alerts, "interval", minutes=settings.scheduler_interval_minutes, id="price-alert-check")
    _scheduler.start()
    logger.info("Alert scheduler started; interval=%s minutes", settings.scheduler_interval_minutes)


def stop_scheduler() -> None:
    global _scheduler
    if _scheduler is not None:
        _scheduler.shutdown(wait=False)
        _scheduler = None
