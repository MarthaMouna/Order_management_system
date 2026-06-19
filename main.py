from fastapi import FastAPI
from database import engine, Base

from routers.product_router import router as product_router
from routers.order_router import router as order_router

from models import product_model
from models import order_model

app = FastAPI(title="E-Commerce Order Management System")

Base.metadata.create_all(bind=engine)

app.include_router(product_router)
app.include_router(order_router)

@app.get("/")
def home():
    return {"message": "E-Commerce Order Management System Running"}