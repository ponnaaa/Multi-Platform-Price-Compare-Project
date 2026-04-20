from __future__ import annotations

import re
from typing import Any

_PRICE_RE = re.compile(r"(?:₹|Rs\.?|INR)?\s*([\d,]+(?:\.\d{1,2})?)")
_PERCENT_RE = re.compile(r"(\d{1,3})\s*%")


def parse_price(value: str | None) -> int | None:
    if not value:
        return None
    match = _PRICE_RE.search(value.replace("\xa0", " "))
    if not match:
        return None
    numeric = match.group(1).replace(",", "")
    try:
        return int(float(numeric))
    except ValueError:
        return None


def parse_discount_percent(value: str | None) -> int | None:
    if not value:
        return None
    match = _PERCENT_RE.search(value)
    return int(match.group(1)) if match else None


def normalize_whitespace(value: str | None) -> str:
    if not value:
        return ""
    return " ".join(value.split())


def safe_int(value: Any, fallback: int = 0) -> int:
    try:
        return int(value)
    except Exception:
        return fallback
