from pydantic import BaseModel


class Offer(BaseModel):
    platform: str
    price: int
    original_price: int
    discount_percent: int
    delivery: str
    buy_url: str


class HistoryPoint(BaseModel):
    date: str
    amazon: int
    flipkart: int
    meesho: int


class Review(BaseModel):
    id: str
    author_name: str
    rating: int
    title: str
    body: str
    verified: bool
    created_at: str


class Product(BaseModel):
    id: str
    name: str
    brand: str
    category: str
    image: str
    best_platform: str
    best_price: int
    max_savings: int
    offers: list[Offer]
    history: list[HistoryPoint]
    rating: float
    reviews_count: int
    reviews: list[Review] = []


class SearchResponse(BaseModel):
    query: str
    products: list[Product]
