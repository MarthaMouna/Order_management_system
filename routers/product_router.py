from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.product_model import Product
from schemas.product_schema import ProductCreate

router = APIRouter()

# Add Product
@router.post("/products")
def add_product(product: ProductCreate):

    if product.price <= 0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")

    db: Session = SessionLocal()

    new_product = Product(
        product_name=product.product_name,
        price=product.price,
        stock=product.stock
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# View Products
@router.get("/products")
def get_products():

    db: Session = SessionLocal()

    return db.query(Product).all()

# Update Product
@router.put("/products/{id}")
def update_product(id: int, product: ProductCreate):

    db: Session = SessionLocal()

    existing_product = db.query(Product).filter(Product.id == id).first()

    if not existing_product:
        raise HTTPException(status_code=404, detail="Product not found")

    existing_product.product_name = product.product_name
    existing_product.price = product.price
    existing_product.stock = product.stock

    db.commit()

    return {"message": "Product updated successfully"}

# Delete Product
@router.delete("/products/{id}")
def delete_product(id: int):

    db: Session = SessionLocal()

    product = db.query(Product).filter(Product.id == id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {"message": "Product deleted successfully"}