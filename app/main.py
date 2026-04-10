from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from datetime import datetime
import os

from app.database import products_container, cart_container, orders_container

app = FastAPI()

# Static files (frontend later)
app.mount("/static", StaticFiles(directory="static"), name="static")


# Root
@app.get("/")
def root():
    return {"message": "Cloudmart API running"}


# Health check (IMPORTANT)
@app.get("/health")
def health():
    try:
        list(products_container.read_all_items(max_item_count=1))
        return {
            "status": "healthy",
            "database": "connected",
            "cosmos_endpoint": os.getenv("COSMOS_ENDPOINT"),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# PRODUCTS
@app.get("/api/v1/products")
def get_products():
    return list(products_container.read_all_items())


@app.get("/api/v1/products/{product_id}")
def get_product(product_id: str):
    try:
        return products_container.read_item(item=product_id, partition_key=product_id)
    except:
        raise HTTPException(status_code=404, detail="Product not found")


# CATEGORIES
@app.get("/api/v1/categories")
def get_categories():
    items = list(products_container.read_all_items())
    return list(set([i["category"] for i in items]))


# CART
@app.post("/api/v1/cart")
def add_to_cart(item: dict):
    cart_container.upsert_item(item)
    return {"message": "Added to cart"}


@app.get("/api/v1/cart/{user_id}")
def get_cart(user_id: str):
    query = f"SELECT * FROM c WHERE c.user_id='{user_id}'"
    return list(cart_container.query_items(query=query, enable_cross_partition_query=True))


# ORDERS
@app.post("/api/v1/orders")
def create_order(order: dict):
    orders_container.upsert_item(order)
    return {"message": "Order created"}


@app.get("/api/v1/orders/{user_id}")
def get_orders(user_id: str):
    query = f"SELECT * FROM c WHERE c.user_id='{user_id}'"
    return list(orders_container.query_items(query=query, enable_cross_partition_query=True))
