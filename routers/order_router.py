from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from models.product_model import Product
from models.order_model import Order
from schemas.order_schema import OrderCreate

router = APIRouter()

# Place Order
@router.post("/orders")
def place_order(order: OrderCreate):

    if order.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")

    db: Session = SessionLocal()

    product = db.query(Product).filter(Product.id == order.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if order.quantity > product.stock:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    total_price = product.price * order.quantity

    product.stock = product.stock - order.quantity

    new_order = Order(
        customer_name=order.customer_name,
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=total_price
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

# View Orders
@router.get("/orders")
def get_orders():

    db: Session = SessionLocal()

    return db.query(Order).all()