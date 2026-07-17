from pydantic import BaseModel, EmailStr
from typing import Optional


# ── Category ──────────────────────────────────────────────────────────────────

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryOut(CategoryBase):
    id: int

    model_config = {"from_attributes": True}


# ── Supplier ──────────────────────────────────────────────────────────────────

class SupplierBase(BaseModel):
    name: str
    contact_email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class SupplierCreate(SupplierBase):
    pass


class SupplierOut(SupplierBase):
    id: int

    model_config = {"from_attributes": True}


# ── Product ───────────────────────────────────────────────────────────────────

class ProductBase(BaseModel):
    name: str
    sku: str
    description: Optional[str] = None
    price: float
    quantity: int = 0
    low_stock_threshold: int = 5
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    low_stock_threshold: Optional[int] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None


class ProductOut(ProductBase):
    id: int
    is_low_stock: bool
    category: Optional[CategoryOut] = None
    supplier: Optional[SupplierOut] = None

    model_config = {"from_attributes": True}


# ── Sale ──────────────────────────────────────────────────────────────────────

class SaleCreate(BaseModel):
    product_id: int
    quantity_sold: int
    sale_price: float
    sale_date: str  # e.g. "2026-06-29"
    note: Optional[str] = None


class SaleOut(SaleCreate):
    id: int
    product: Optional[ProductOut] = None

    model_config = {"from_attributes": True}
