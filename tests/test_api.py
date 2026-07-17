"""
Unit tests for the Inventory Management API.
Uses an in-memory SQLite database — no Docker or PostgreSQL required.
Run: pytest tests/ -v
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

# ── in-memory SQLite for tests ────────────────────────────────────────────────
TEST_DB_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


# ── helpers ───────────────────────────────────────────────────────────────────
def make_category(name="Electronics"):
    return client.post("/categories/", json={"name": name}).json()

def make_supplier(name="Test Supplier"):
    return client.post("/suppliers/", json={"name": name, "contact_email": "test@example.com"}).json()

def make_product(**kwargs):
    defaults = {"name": "Test Product", "sku": "TEST-001", "price": 100.0, "quantity": 10}
    defaults.update(kwargs)
    return client.post("/products/", json=defaults).json()


# ── health check ──────────────────────────────────────────────────────────────
def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


# ── category tests ────────────────────────────────────────────────────────────
def test_create_category():
    r = client.post("/categories/", json={"name": "Electronics", "description": "Gadgets"})
    assert r.status_code == 201
    assert r.json()["name"] == "Electronics"

def test_list_categories():
    make_category("Electronics")
    make_category("Stationery")
    r = client.get("/categories/")
    assert r.status_code == 200
    assert len(r.json()) == 2

def test_delete_category():
    cat = make_category()
    r = client.delete(f"/categories/{cat['id']}")
    assert r.status_code == 204
    r2 = client.get(f"/categories/{cat['id']}")
    assert r2.status_code == 404


# ── supplier tests ────────────────────────────────────────────────────────────
def test_create_supplier():
    r = client.post("/suppliers/", json={"name": "TechDistrib", "contact_email": "td@example.com"})
    assert r.status_code == 201
    assert r.json()["name"] == "TechDistrib"

def test_update_supplier():
    sup = make_supplier()
    r = client.patch(f"/suppliers/{sup['id']}", json={"name": "Updated Name"})
    assert r.status_code == 200
    assert r.json()["name"] == "Updated Name"

def test_get_supplier_not_found():
    r = client.get("/suppliers/9999")
    assert r.status_code == 404


# ── product tests ─────────────────────────────────────────────────────────────
def test_create_product():
    r = client.post("/products/", json={"name": "USB Hub", "sku": "ELEC-001", "price": 1490.0, "quantity": 20})
    assert r.status_code == 201
    data = r.json()
    assert data["sku"] == "ELEC-001"
    assert data["is_low_stock"] is False

def test_product_low_stock_flag():
    r = client.post("/products/", json={"name": "Low Item", "sku": "LOW-001", "price": 50.0, "quantity": 2, "low_stock_threshold": 5})
    assert r.status_code == 201
    assert r.json()["is_low_stock"] is True

def test_update_product_quantity():
    prod = make_product(quantity=10)
    r = client.patch(f"/products/{prod['id']}", json={"quantity": 0})
    assert r.status_code == 200
    assert r.json()["quantity"] == 0
    assert r.json()["is_low_stock"] is True

def test_delete_product():
    prod = make_product()
    r = client.delete(f"/products/{prod['id']}")
    assert r.status_code == 204

def test_search_products():
    make_product(name="Apple iPhone Case", sku="CASE-001")
    make_product(name="Samsung Charger", sku="CHR-001")
    r = client.get("/products/?search=iphone")
    assert r.status_code == 200
    results = r.json()
    assert len(results) == 1
    assert "iPhone" in results[0]["name"]

def test_filter_low_stock_only():
    make_product(sku="A-001", quantity=1, low_stock_threshold=5)
    make_product(sku="A-002", quantity=50, low_stock_threshold=5)
    make_product(sku="A-003", quantity=3, low_stock_threshold=5)
    r = client.get("/products/?low_stock_only=true")
    assert r.status_code == 200
    assert len(r.json()) == 2

def test_filter_by_category():
    cat = make_category("Drinks")
    make_product(sku="D-001", category_id=cat["id"])
    make_product(sku="D-002")
    r = client.get(f"/products/?category_id={cat['id']}")
    assert r.status_code == 200
    assert len(r.json()) == 1

def test_get_product_not_found():
    r = client.get("/products/9999")
    assert r.status_code == 404


# ── sales tests ───────────────────────────────────────────────────────────────
def test_create_sale():
    prod = make_product(quantity=10, price=100.0)
    r = client.post("/sales/", json={
        "product_id": prod["id"], "quantity_sold": 3,
        "sale_price": 100.0, "sale_date": "2026-06-29"
    })
    assert r.status_code == 201
    assert r.json()["quantity_sold"] == 3

def test_sale_reduces_stock():
    prod = make_product(quantity=10)
    client.post("/sales/", json={
        "product_id": prod["id"], "quantity_sold": 4,
        "sale_price": 100.0, "sale_date": "2026-06-29"
    })
    r = client.get(f"/products/{prod['id']}")
    assert r.json()["quantity"] == 6

def test_sale_insufficient_stock():
    prod = make_product(quantity=2)
    r = client.post("/sales/", json={
        "product_id": prod["id"], "quantity_sold": 10,
        "sale_price": 100.0, "sale_date": "2026-06-29"
    })
    assert r.status_code == 400

def test_sale_product_not_found():
    r = client.post("/sales/", json={
        "product_id": 9999, "quantity_sold": 1,
        "sale_price": 50.0, "sale_date": "2026-06-29"
    })
    assert r.status_code == 404

def test_delete_sale_restores_stock():
    prod = make_product(quantity=10)
    sale = client.post("/sales/", json={
        "product_id": prod["id"], "quantity_sold": 5,
        "sale_price": 100.0, "sale_date": "2026-06-29"
    }).json()
    client.delete(f"/sales/{sale['id']}")
    r = client.get(f"/products/{prod['id']}")
    assert r.json()["quantity"] == 10

def test_list_sales_filter_by_product():
    prod1 = make_product(sku="S-001", quantity=20)
    prod2 = make_product(sku="S-002", quantity=20)
    client.post("/sales/", json={"product_id": prod1["id"], "quantity_sold": 1, "sale_price": 10.0, "sale_date": "2026-06-29"})
    client.post("/sales/", json={"product_id": prod2["id"], "quantity_sold": 1, "sale_price": 10.0, "sale_date": "2026-06-29"})
    r = client.get(f"/sales/?product_id={prod1['id']}")
    assert len(r.json()) == 1
