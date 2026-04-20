from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Price Compare API"
    jwt_secret: str = "change-me"
    mongodb_uri: str = "mongodb://localhost:27017"
    database_name: str = "price_compare"
    cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    scraper_mode: str = "demo"  # demo | hybrid | live
    scraper_driver: str = "http"  # http | playwright
    scraper_timeout_seconds: int = 20
    scraper_headless: bool = True
    scraper_user_agent: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
    scheduler_enabled: bool = True
    scheduler_interval_minutes: int = 30
    platform_base_urls: dict[str, str] = Field(
        default_factory=lambda: {
            "amazon": "https://www.amazon.in/s?k={query}",
            "flipkart": "https://www.flipkart.com/search?q={query}",
            "meesho": "https://www.meesho.com/search?q={query}",
        }
    )

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)


settings = Settings()
