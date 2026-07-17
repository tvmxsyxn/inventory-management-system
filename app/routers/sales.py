from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/sales", tags=["Sales"])


@router.get("/", response_model=list[schemas.SaleOut])
def list_sales(
    product_id: Optional[int] = Query(None, description="Filter by product"),
    db: Session = Depends(get_db),
):
    return crud.get_sales(db, product_id)


@router.post("/", response_model=schemas.SaleOut, status_code=201)
def create_sale(data: schemas.SaleCreate, db: Session = Depends(get_db)):
    sale, error = crud.create_sale(db, data)
    if error == "product_not_found":
        raise HTTPException(status_code=404, detail="Product not found")
    if error == "insufficient_stock":
        raise HTTPException(status_code=400, detail="Insufficient stock for this sale")
    return sale


@router.delete("/{sale_id}", status_code=204)
def delete_sale(sale_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_sale(db, sale_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Sale not found")
