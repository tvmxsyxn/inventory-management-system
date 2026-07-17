# Inventory Management System

A REST API for managing products, suppliers, categories, and sales for a small retail business.  
Built with **Python · FastAPI · PostgreSQL · SQLAlchemy · Docker Compose**.

---

## Features

- Product, supplier, and category management (full CRUD)
- Sales recording with automatic stock reduction
- Low-stock alerts - `is_low_stock` flag on every product
- Search products by name or SKU
- Filter by category, supplier, or low-stock status
- Interactive API documentation via Swagger UI at `/docs`
- Database seed script with sample data
- 21 automated tests with pytest

---

## Quick Start (Docker Compose)

```bash
git clone https://github.com/tvmxsyxn/inventory-management-system.git
cd inventory-management-system
docker compose up --build
```

Seed the database with sample data:

```bash
docker compose exec api python scripts/seed.py
```

Open Swagger UI: **http://localhost:8000/docs**

---

## Run Locally (without Docker)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open: **http://localhost:8000/docs**

---

## Run Tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```

Tests use an in-memory SQLite database — no PostgreSQL needed.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products/` | List products (search, filter, low-stock) |
| POST | `/products/` | Create product |
| GET | `/products/{id}` | Get product by ID |
| PATCH | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |
| GET | `/suppliers/` | List suppliers |
| POST | `/suppliers/` | Create supplier |
| PATCH | `/suppliers/{id}` | Update supplier |
| DELETE | `/suppliers/{id}` | Delete supplier |
| GET | `/categories/` | List categories |
| POST | `/categories/` | Create category |
| DELETE | `/categories/{id}` | Delete category |
| GET | `/sales/` | List sales (filter by product) |
| POST | `/sales/` | Record a sale |
| DELETE | `/sales/{id}` | Delete sale (restores stock) |

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.12 |
| Framework | FastAPI 0.115 |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.0 |
| Validation | Pydantic v2 |
| Testing | pytest + httpx |
| Deployment | Docker + Docker Compose |
| API Docs | Swagger UI (built-in) |

---

## Practice Info

**Student:** Tumasyan Artem Yurikovich, AIb-24-1  
**Supervisor:** Nazih Errahel  
**Period:** 29.06.2026 – 25.07.2026  
**Institution:** Baikal School of BRICS, IRNITU
