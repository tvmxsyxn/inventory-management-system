from sqlalchemy.orm import Session
from sqlalchemy import or_
from app import models, schemas


# ── Categories ────────────────────────────────────────────────────────────────

def get_categories(db: Session):
    return db.query(models.Category).all()


def get_category(db: Session, category_id: int):
    return db.query(models.Category).filter(models.Category.id == category_id).first()


def create_category(db: Session, data: schemas.CategoryCreate):
    obj = models.Category(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def delete_category(db: Session, category_id: int):
    obj = get_category(db, category_id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj


# ── Suppliers ─────────────────────────────────────────────────────────────────

def get_suppliers(db: Session):
    return db.query(models.Supplier).all()


def get_supplier(db: Session, supplier_id: int):
    return db.query(models.Supplier).filter(models.Supplier.id == supplier_id).first()


def create_supplier(db: Session, data: schemas.SupplierCreate):
    obj = models.Supplier(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_supplier(db: Session, supplier_id: int, data: schemas.SupplierCreate):
    obj = get_supplier(db, supplier_id)
    if obj:
        for key, val in data.model_dump(exclude_unset=True).items():
            setattr(obj, key, val)
        db.commit()
        db.refresh(obj)
    return obj


def delete_supplier(db: Session, supplier_id: int):
    obj = get_supplier(db, supplier_id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj


# ── Products ──────────────────────────────────────────────────────────────────

def get_products(
    db: Session,
    search: str | None = None,
    category_id: int | None = None,
    supplier_id: int | None = None,
    low_stock_only: bool = False,
    skip: int = 0,
    limit: int = 100,
):
    query = db.query(models.Product)

    if search:
        query = query.filter(
            or_(
                models.Product.name.ilike(f"%{search}%"),
                models.Product.sku.ilike(f"%{search}%"),
            )
        )
    if category_id is not None:
        query = query.filter(models.Product.category_id == category_id)
    if supplier_id is not None:
        query = query.filter(models.Product.supplier_id == supplier_id)
    if low_stock_only:
        query = query.filter(
            models.Product.quantity <= models.Product.low_stock_threshold
        )

    return query.offset(skip).limit(limit).all()


def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()


def create_product(db: Session, data: schemas.ProductCreate):
    obj = models.Product(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_product(db: Session, product_id: int, data: schemas.ProductUpdate):
    obj = get_product(db, product_id)
    if obj:
        for key, val in data.model_dump(exclude_unset=True).items():
            setattr(obj, key, val)
        db.commit()
        db.refresh(obj)
    return obj


def delete_product(db: Session, product_id: int):
    obj = get_product(db, product_id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj


# ── Sales ─────────────────────────────────────────────────────────────────────

def get_sales(db: Session, product_id: int | None = None):
    query = db.query(models.Sale)
    if product_id is not None:
        query = query.filter(models.Sale.product_id == product_id)
    return query.order_by(models.Sale.id.desc()).all()


def create_sale(db: Session, data: schemas.SaleCreate):
    product = get_product(db, data.product_id)
    if not product:
        return None, "product_not_found"
    if product.quantity < data.quantity_sold:
        return None, "insufficient_stock"

    product.quantity -= data.quantity_sold

    sale = models.Sale(**data.model_dump())
    db.add(sale)
    db.commit()
    db.refresh(sale)
    return sale, None


def delete_sale(db: Session, sale_id: int):
    obj = db.query(models.Sale).filter(models.Sale.id == sale_id).first()
    if obj:
        # restore stock
        product = get_product(db, obj.product_id)
        if product:
            product.quantity += obj.quantity_sold
        db.delete(obj)
        db.commit()
    return obj
