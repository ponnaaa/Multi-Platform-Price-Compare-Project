import time
from copy import deepcopy
from typing import Any

cache: dict[str, dict[str, Any]] = {}

CACHE_TTL = 60 * 60 * 24  # 24 hours


def _normalize_query(query: str) -> str:
    return " ".join(query.lower().strip().split())


def get_cached(query: str):
    key = _normalize_query(query)
    data = cache.get(key)

    if not data:
        return None

    if time.time() - data["timestamp"] > CACHE_TTL:
        return None

    return deepcopy(data)


def set_cache(query: str, products, source: str = "cache"):
    key = _normalize_query(query)
    cache[key] = {
        "products": deepcopy(products),
        "source": source,
        "timestamp": time.time(),
    }