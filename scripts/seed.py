"""
Seed the database with sample data for demo purposes.
Run: python scripts/seed.py
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine, Base
from app import models

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Clear existing data
db.query(models.Product).delete()
db.query(models.Supplier).delete()
db.query(models.Category).delete()
db.commit()

# Categories
categories = [
    models.Category(name="Electronics", description="Electronic devices and accessories"),
    models.Category(name="Stationery", description="Office and school supplies"),
    models.Category(name="Beverages", description="Drinks and liquid refreshments"),
    models.Category(name="Snacks", description="Packaged food and snacks"),
]
db.add_all(categories)
db.commit()

# Suppliers
suppliers = [
    models.Supplier(name="TechDistrib Ltd.", contact_email="orders@techdistrib.com", phone="+7 999 100 0001", address="Moscow, Lenina 1"),
    models.Supplier(name="OfficeWorld", contact_email="supply@officeworld.ru", phone="+7 999 200 0002", address="Irkutsk, Karla Marksa 12"),
    models.Supplier(name="FoodTrade Co.", contact_email="sales@foodtrade.ru", phone="+7 999 300 0003", address="Novosibirsk, Sovetskaya 5"),
]
db.add_all(suppliers)
db.commit()

# Products
products = [
    models.Product(name="USB-C Hub 7-in-1", sku="ELEC-001", price=1490.0, quantity=23, low_stock_threshold=5, category_id=1, supplier_id=1),
    models.Product(name="Wireless Mouse Logitech M185", sku="ELEC-002", price=890.0, quantity=4, low_stock_threshold=5, category_id=1, supplier_id=1),
    models.Product(name="HDMI Cable 2m", sku="ELEC-003", price=350.0, quantity=60, low_stock_threshold=10, category_id=1, supplier_id=1),
    models.Product(name="A4 Paper Ream 500 sheets", sku="STAT-001", price=320.0, quantity=3, low_stock_threshold=5, category_id=2, supplier_id=2),
    models.Product(name="Ballpoint Pen Blue (box 50)", sku="STAT-002", price=210.0, quantity=18, low_stock_threshold=5, category_id=2, supplier_id=2),
    models.Product(name="Sticky Notes 76x76 (pack 4)", sku="STAT-003", price=95.0, quantity=45, low_stock_threshold=10, category_id=2, supplier_id=2),
    models.Product(name="Mineral Water 0.5L (pack 12)", sku="BEV-001", price=180.0, quantity=2, low_stock_threshold=5, category_id=3, supplier_id=3),
    models.Product(name="Green Tea Bags (100 pcs)", sku="BEV-002", price=140.0, quantity=30, low_stock_threshold=5, category_id=3, supplier_id=3),
    models.Product(name="Potato Chips 150g", sku="SNK-001", price=75.0, quantity=5, low_stock_threshold=10, category_id=4, supplier_id=3),
    models.Product(name="Chocolate Bar Dark 90g", sku="SNK-002", price=110.0, quantity=0, low_stock_threshold=5, category_id=4, supplier_id=3),
]
db.add_all(products)
db.commit()
db.close()

print("Database seeded successfully.")
print(f"  Categories : {len(categories)}")
print(f"  Suppliers  : {len(suppliers)}")
print(f"  Products   : {len(products)}")
print(f"  Low stock  : {sum(1 for p in products if p.quantity <= p.low_stock_threshold)}")
