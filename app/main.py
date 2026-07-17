from fastapi import FastAPI
from app.database import engine, Base
from app.routers import products, suppliers, categories, sales

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Management System",
    description="REST API for managing products, suppliers, stock levels, and sales for a small retail business.",
    version="1.0.0",
)

app.include_router(products.router)
app.include_router(suppliers.router)
app.include_router(categories.router)
app.include_router(sales.router)


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Inventory Management API is running."}
