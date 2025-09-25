from minquadb.core import MinquaDB
from minquadb.storage import save_db, load_db

# Load DB fresh (ignore old DB file if you want to test clean)
db = MinquaDB()  # create new DB instance

# Create 'products' collection
db.create_collection("products")
products = db.get_collection("products")

# Insert sample products
products.insert({"name": "Laptop", "price": 1200, "category": "Electronics", "stock": 15})
products.insert({"name": "Smartphone", "price": 800, "category": "Electronics", "stock": 30})
products.insert({"name": "Desk Chair", "price": 150, "category": "Furniture", "stock": 20})
products.insert({"name": "Pen", "price": 2, "category": "Stationery", "stock": 100})

# Print all products to verify insertion
print("All products:", products.documents)

# Find all products but project only 'name' and 'price'
results = products.find({}, projection=["name", "price","category"])
print("Projection results (name and price):", results)

# Find products with price > 100, project 'name', 'category', and 'stock'
filtered_results = products.find({"price": {"$gt": 100}}, projection=["name", "category", "stock"])
print("Filtered & projected results (price > 100):", filtered_results)

# Save DB to file
save_db(db)


results = products.find({}, projection=["name", "category", "stock"])
products.canvas(results)