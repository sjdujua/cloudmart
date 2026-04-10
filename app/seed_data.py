from app.database import products_container

products = [
    {"id": "1", "name": "Laptop", "category": "Electronics", "price": 999.99},
    {"id": "2", "name": "Phone", "category": "Electronics", "price": 699.99},
    {"id": "3", "name": "Headphones", "category": "Electronics", "price": 199.99},
    {"id": "4", "name": "T-Shirt", "category": "Clothing", "price": 19.99},
    {"id": "5", "name": "Jeans", "category": "Clothing", "price": 49.99},
    {"id": "6", "name": "Jacket", "category": "Clothing", "price": 89.99},
    {"id": "7", "name": "Book", "category": "Books", "price": 9.99},
    {"id": "8", "name": "Notebook", "category": "Books", "price": 5.99}
]

for p in products:
    products_container.upsert_item(p)

print("Seed data inserted successfully!")
