from __future__ import annotations

from app.core.config import settings
from app.scrapers.base import BaseScraper
from app.scrapers.demo_platform import DemoPlatformScraper
from app.scrapers.live_platforms import AmazonScraper, FlipkartScraper, HybridScraper, MeeshoScraper


def build_scrapers() -> list[BaseScraper]:
    mode = settings.scraper_mode.lower().strip()
    demo_scrapers = [
        DemoPlatformScraper("Amazon"),
        DemoPlatformScraper("Flipkart"),
        DemoPlatformScraper("Meesho"),
    ]
    live_scrapers = [AmazonScraper(), FlipkartScraper(), MeeshoScraper()]

    if mode == "live":
        return live_scrapers
    if mode == "hybrid":
        return [
            HybridScraper("amazon", live_scrapers[0], demo_scrapers[0]),
            HybridScraper("flipkart", live_scrapers[1], demo_scrapers[1]),
            HybridScraper("meesho", live_scrapers[2], demo_scrapers[2]),
        ]
    return demo_scrapers
