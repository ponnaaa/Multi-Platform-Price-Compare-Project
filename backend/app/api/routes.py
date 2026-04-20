from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

from app.jobs.alerts import evaluate_alerts
from app.schemas.auth import AuthResponse, LoginRequest, SignupRequest
from app.schemas.product import Product, Review, SearchResponse
from app.services.auth_service import AuthService
from app.services.product_service import ProductService

router = APIRouter()
products = ProductService()
auth = AuthService()


class FavoriteRequest(BaseModel):
    email: EmailStr
    product_id: str


class AlertRequest(BaseModel):
    email: EmailStr
    product_id: str
    target_price: int


@router.get("/search", response_model=SearchResponse)
async def search_products(q: str) -> dict:
    return await products.search(q)


@router.get("/products/featured", response_model=list[Product])
async def featured_products() -> list[dict]:
    return await products.featured_products()


@router.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str) -> dict:
    product = await products.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("/products/{product_id}/reviews", response_model=list[Review])
async def get_reviews(product_id: str) -> list[dict]:
    product = await products.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product.get("reviews", [])


@router.get("/products/{product_id}/recommendations", response_model=list[Product])
async def get_recommendations(product_id: str) -> list[dict]:
    return await products.recommendations(product_id)


@router.post("/auth/signup", response_model=AuthResponse)
async def signup(payload: SignupRequest) -> dict:
    user = await auth.signup(payload.full_name, payload.email, payload.password)
    token = auth.create_token(user)
    return {"access_token": token, "user": {"full_name": user["full_name"], "email": user["email"]}}


@router.post("/auth/login", response_model=AuthResponse)
async def login(payload: LoginRequest) -> dict:
    user = await auth.login(payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.create_token(user)
    return {"access_token": token, "user": {"full_name": user["full_name"], "email": user["email"]}}


@router.get("/favorites")
async def favorites(email: EmailStr) -> list[dict]:
    return await products.get_favorites(str(email))


@router.post("/favorites")
async def add_favorite(payload: FavoriteRequest) -> dict:
    product = await products.add_favorite(str(payload.email), payload.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"status": "saved", "product": product}


@router.delete("/favorites/{product_id}")
async def remove_favorite(product_id: str, email: EmailStr) -> dict:
    await products.remove_favorite(str(email), product_id)
    return {"status": "removed", "product_id": product_id}


@router.get("/alerts")
async def alerts(email: EmailStr) -> list[dict]:
    return await products.get_alerts(str(email))


@router.post("/alerts")
async def create_alert(payload: AlertRequest) -> dict:
    product = await products.get_product(payload.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    alert = await products.create_alert(str(payload.email), payload.product_id, payload.target_price)
    return {"status": "created", "alert": alert}


@router.get("/notifications")
async def notifications(email: EmailStr) -> list[dict]:
    return await products.get_notifications(str(email))


@router.post("/alerts/run-check")
async def run_alert_check() -> dict:
    notifications = await evaluate_alerts()
    return {"status": "completed", "triggered": len(notifications), "notifications": notifications}
