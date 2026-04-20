# Price/Compare — Multi-Platform Price Comparison App

A full-stack demo implementation inspired by the provided screenshots and the uploaded project PDF.

## What this version includes

- Next.js frontend styled to match the shared screenshots closely
- FastAPI backend with search, products, auth, favorites, alerts, and notifications APIs
- MongoDB-ready repository with automatic fallback to in-memory demo data
- Search normalization and unified multi-platform comparison flow
- Reviews, recommendations, price history, and product detail views
- Scraper registry with **demo**, **hybrid**, and **live** modes
- Live scraper adapters for Amazon, Flipkart, and Meesho using `httpx + BeautifulSoup`
- Optional Playwright page rendering for dynamic marketplaces
- Scheduled price-alert checks with APScheduler

## Important limitation

The live scrapers are included as a practical starter implementation.
They are not guaranteed to stay stable against production marketplace pages forever, because those sites change markup frequently and may use anti-bot protections. For stable production scraping, you will still need site-by-site selector maintenance, retries, throttling, and proxy handling.

## Stack

- **Frontend:** Next.js, TypeScript, Tailwind CSS, Recharts
- **Backend:** FastAPI, Python
- **Database:** MongoDB via Motor
- **Scraping architecture:** Playwright / BeautifulSoup-ready adapter pattern
- **Scheduling:** APScheduler
- **Auth:** JWT + bcrypt hashing
- **Deployment:** Docker + Docker Compose

## Project structure

```text
price-compare/
  frontend/
  backend/
  docker-compose.yml
```

## Quick start

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

If you want Playwright rendering:

```bash
playwright install chromium
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:
- Frontend: http://localhost:3000
- Backend docs: http://localhost:8000/docs

## Docker

```bash
docker compose up --build
```

## Demo search queries

- iphone
- samsung
- dell
- hp
- nike

## Environment variables

### frontend/.env.local

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### backend/.env

```env
APP_NAME=Price Compare API
JWT_SECRET=change-me
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=price_compare
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
SCRAPER_MODE=demo
SCRAPER_DRIVER=http
SCRAPER_TIMEOUT_SECONDS=20
SCRAPER_HEADLESS=true
SCHEDULER_ENABLED=true
SCHEDULER_INTERVAL_MINUTES=30
```

## Scraper modes

- `demo`: uses seeded product data only
- `hybrid`: tries live scraping first, falls back to seeded data
- `live`: uses live scraper adapters only

## Scraper drivers

- `http`: fast HTML fetch via `httpx`
- `playwright`: browser-rendered HTML for more dynamic pages

## API overview

### Search and products
- `GET /api/search?q=iphone`
- `GET /api/products/featured`
- `GET /api/products/{product_id}`
- `GET /api/products/{product_id}/reviews`
- `GET /api/products/{product_id}/recommendations`

### Auth
- `POST /api/auth/signup`
- `POST /api/auth/login`

### Favorites
- `GET /api/favorites?email=demo@pricecompare.com`
- `POST /api/favorites`
- `DELETE /api/favorites/{product_id}?email=demo@pricecompare.com`

### Alerts and notifications
- `GET /api/alerts?email=demo@pricecompare.com`
- `POST /api/alerts`
- `POST /api/alerts/run-check`
- `GET /api/notifications?email=demo@pricecompare.com`

## Notes

- MongoDB is optional. If it is not running, the app still works with seeded demo data.
- Search groups platform offers into a unified product response.
- If a live-scraped result does not match the seeded catalog, the backend still builds an external product response dynamically.
- The scheduler checks saved alerts on a fixed interval and can also be triggered manually.
- This version is a stronger foundation for real scraping and price tracking, while keeping the demo flow working.
