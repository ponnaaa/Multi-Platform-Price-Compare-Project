from __future__ import annotations

import asyncio
from typing import Any

import httpx
from bs4 import BeautifulSoup

from app.core.config import settings
from app.scrapers.base import BaseScraper
from app.scrapers.utils import normalize_whitespace, parse_discount_percent, parse_price

try:
    from playwright.async_api import async_playwright
except Exception:  # pragma: no cover
    async_playwright = None


class HTMLScraperBase(BaseScraper):
    async def fetch_html_http(self, url: str) -> str:
        headers = {"User-Agent": settings.scraper_user_agent, "Accept-Language": "en-IN,en;q=0.9"}
        timeout = httpx.Timeout(settings.scraper_timeout_seconds)
        async with httpx.AsyncClient(headers=headers, timeout=timeout, follow_redirects=True) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.text

    async def fetch_html_playwright(self, url: str) -> str:
        if async_playwright is None:
            return await self.fetch_html_http(url)
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=settings.scraper_headless)
            page = await browser.new_page(user_agent=settings.scraper_user_agent)
            try:
                await page.goto(url, wait_until="domcontentloaded", timeout=settings.scraper_timeout_seconds * 1000)
                await page.wait_for_timeout(1500)
                return await page.content()
            finally:
                await browser.close()

    async def fetch_html(self, url: str) -> str:
        if settings.scraper_driver.lower().strip() == "playwright":
            return await self.fetch_html_playwright(url)
        return await self.fetch_html_http(url)

    async def search(self, query: str) -> list[dict[str, Any]]:
        url = self.build_search_url(query)
        if not url:
            return []
        try:
            html = await self.fetch_html(url)
            return self.parse_search_results(html, query)
        except Exception:
            return []

    def parse_search_results(self, html: str, query: str) -> list[dict[str, Any]]:
        raise NotImplementedError


class AmazonScraper(HTMLScraperBase):
    def __init__(self) -> None:
        super().__init__("amazon")

    def parse_search_results(self, html: str, query: str) -> list[dict[str, Any]]:
        soup = BeautifulSoup(html, "html.parser")
        results: list[dict[str, Any]] = []
        for card in soup.select('[data-component-type="s-search-result"]')[:8]:
            title_el = card.select_one("h2 span")
            price_el = card.select_one(".a-price .a-offscreen")
            link_el = card.select_one("h2 a")
            image_el = card.select_one("img.s-image")
            rating_el = card.select_one(".a-icon-alt")
            if not title_el or not price_el or not link_el:
                continue
            title = normalize_whitespace(title_el.get_text(" ", strip=True))
            price = parse_price(price_el.get_text(" ", strip=True))
            if not price:
                continue
            results.append({
                "id": self.make_canonical_id(title),
                "canonical_name": title,
                "brand": title.split()[0] if title else "Unknown",
                "category": self.guess_category(query, title),
                "image": image_el.get("src", "") if image_el else "",
                "platform": "Amazon",
                "price": price,
                "original_price": price,
                "discount_percent": 0,
                "delivery": "Check delivery",
                "buy_url": f'https://www.amazon.in{link_el.get("href", "")}',
                "rating": self.parse_rating(rating_el.get_text(" ", strip=True) if rating_el else None),
                "reviews_count": 0,
            })
        return results

    @staticmethod
    def parse_rating(value: str | None) -> float:
        if not value:
            return 0.0
        try:
            return float(value.split()[0])
        except Exception:
            return 0.0

    @staticmethod
    def guess_category(query: str, title: str) -> str:
        text = f"{query} {title}".lower()
        if "iphone" in text or "galaxy" in text or "phone" in text:
            return "Smartphones"
        if "laptop" in text or "xps" in text or "pavilion" in text or "macbook" in text:
            return "Laptops"
        if "shoe" in text or "sneaker" in text or "nike" in text:
            return "Shoes"
        return "Electronics"

    @staticmethod
    def make_canonical_id(title: str) -> str:
        token = "-".join(title.lower().split()[:8])
        return f"ext-{token}"


class FlipkartScraper(HTMLScraperBase):
    def __init__(self) -> None:
        super().__init__("flipkart")

    def parse_search_results(self, html: str, query: str) -> list[dict[str, Any]]:
        soup = BeautifulSoup(html, "html.parser")
        results: list[dict[str, Any]] = []
        selectors = ["div[data-id]", "a.CGtC98", "div._75nlfW"]
        seen_titles: set[str] = set()
        for selector in selectors:
            for card in soup.select(selector)[:12]:
                title_el = card.select_one("div.KzDlHZ, a.WKTcLC, a.CGtC98, div._4rR01T")
                price_el = card.select_one("div.Nx9bqj, div._30jeq3")
                image_el = card.select_one("img")
                link_el = card if card.name == "a" else card.select_one("a[href]")
                discount_el = card.select_one("div.UkUFwK, div._3Ay6Sb span")
                if not title_el or not price_el:
                    continue
                title = normalize_whitespace(title_el.get_text(" ", strip=True))
                if not title or title in seen_titles:
                    continue
                seen_titles.add(title)
                price = parse_price(price_el.get_text(" ", strip=True))
                if not price:
                    continue
                href = link_el.get("href", "") if link_el else ""
                results.append({
                    "id": AmazonScraper.make_canonical_id(title),
                    "canonical_name": title,
                    "brand": title.split()[0] if title else "Unknown",
                    "category": AmazonScraper.guess_category(query, title),
                    "image": image_el.get("src", "") if image_el else "",
                    "platform": "Flipkart",
                    "price": price,
                    "original_price": price,
                    "discount_percent": parse_discount_percent(discount_el.get_text(" ", strip=True) if discount_el else None) or 0,
                    "delivery": "Check delivery",
                    "buy_url": f'https://www.flipkart.com{href}' if href.startswith('/') else href,
                    "rating": 0.0,
                    "reviews_count": 0,
                })
                if len(results) >= 8:
                    return results
        return results


class MeeshoScraper(HTMLScraperBase):
    def __init__(self) -> None:
        super().__init__("meesho")

    def parse_search_results(self, html: str, query: str) -> list[dict[str, Any]]:
        soup = BeautifulSoup(html, "html.parser")
        results: list[dict[str, Any]] = []
        for card in soup.select("a[href*='/p/'], div[class*='ProductList__GridCol']")[:10]:
            title_el = card.select_one("p, h2, h3")
            price_el = card.find(string=lambda s: isinstance(s, str) and "₹" in s)
            image_el = card.select_one("img")
            if not title_el or not price_el:
                continue
            title = normalize_whitespace(title_el.get_text(" ", strip=True))
            price = parse_price(str(price_el))
            if not title or not price:
                continue
            href = card.get("href", "") if getattr(card, "attrs", None) else ""
            results.append({
                "id": AmazonScraper.make_canonical_id(title),
                "canonical_name": title,
                "brand": title.split()[0] if title else "Unknown",
                "category": AmazonScraper.guess_category(query, title),
                "image": image_el.get("src", "") if image_el else "",
                "platform": "Meesho",
                "price": price,
                "original_price": price,
                "discount_percent": 0,
                "delivery": "Check delivery",
                "buy_url": f'https://www.meesho.com{href}' if href.startswith('/') else href,
                "rating": 0.0,
                "reviews_count": 0,
            })
        return results


class HybridScraper(BaseScraper):
    def __init__(self, platform: str, live: BaseScraper, fallback: BaseScraper) -> None:
        super().__init__(platform)
        self.live = live
        self.fallback = fallback

    async def search(self, query: str) -> list[dict[str, Any]]:
        live_results = await self.live.search(query)
        if live_results:
            return live_results
        return await self.fallback.search(query)


async def run_parallel(scrapers: list[BaseScraper], query: str) -> list[list[dict[str, Any]]]:
    return await asyncio.gather(*(scraper.search(query) for scraper in scrapers))
