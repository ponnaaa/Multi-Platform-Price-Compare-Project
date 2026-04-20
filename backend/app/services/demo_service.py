from typing import Any


def get_demo_products(query: str) -> list[dict[str, Any]]:
    q = query.strip() or "Popular Product"

    return [
        {
            "id": f"demo-{q.lower().replace(' ', '-')}-1",
            "name": f"{q} Demo Model 1",
            "brand": "DemoBrand",
            "category": "Electronics",
            "image": "https://via.placeholder.com/400x400?text=Demo+Product",
            "rating": 4.2,
            "reviews_count": 120,
            "history": [],
            "reviews": [],
            "offers": [
                {
                    "platform": "Demo Store",
                    "price": 49999,
                    "original_price": 54999,
                    "discount_percent": 9,
                    "delivery": "Demo delivery",
                    "buy_url": "#",
                }
            ],
            "best_platform": "Demo Store",
            "best_price": 49999,
            "max_savings": 5000,
        },
        {
            "id": f"demo-{q.lower().replace(' ', '-')}-2",
            "name": f"{q} Demo Model 2",
            "brand": "DemoBrand",
            "category": "Electronics",
            "image": "https://via.placeholder.com/400x400?text=Demo+Product",
            "rating": 4.0,
            "reviews_count": 80,
            "history": [],
            "reviews": [],
            "offers": [
                {
                    "platform": "Demo Store",
                    "price": 39999,
                    "original_price": 45999,
                    "discount_percent": 13,
                    "delivery": "Demo delivery",
                    "buy_url": "#",
                }
            ],
            "best_platform": "Demo Store",
            "best_price": 39999,
            "max_savings": 6000,
        },
    ]
