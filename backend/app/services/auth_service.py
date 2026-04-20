from __future__ import annotations

from datetime import datetime, timedelta, timezone

from jose import jwt
from passlib.context import CryptContext

from app.core.config import settings
from app.db.repository import repository

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

DEMO_USER = {
    "id": "user-demo",
    "full_name": "Demo User",
    "email": "demo@pricecompare.com",
    "password_hash": pwd_context.hash("demo1234"),
}


class AuthService:
    async def signup(self, full_name: str, email: str, password: str) -> dict:
        existing = await repository.get_user_by_email(email)
        if existing:
            return existing
        user = {
            "id": f"user-{email.split('@')[0]}",
            "full_name": full_name,
            "email": email,
            "password_hash": pwd_context.hash(password),
        }
        return await repository.upsert_user(user)

    async def login(self, email: str, password: str) -> dict | None:
        user = await repository.get_user_by_email(email)
        if not user and email == DEMO_USER["email"]:
            user = await repository.upsert_user(DEMO_USER)
        if not user:
            return None
        if not pwd_context.verify(password, user["password_hash"]):
            return None
        return user

    def create_token(self, user: dict) -> str:
        payload = {
            "sub": user["email"],
            "name": user["full_name"],
            "exp": datetime.now(tz=timezone.utc) + timedelta(hours=8),
        }
        return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")
