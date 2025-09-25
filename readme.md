# MinquaDB 📦
A lightweight, document-based NoSQL-style database written in Python — inspired by MongoDB, built from scratch.

---

## 🚀 Features

- Simple document storage (JSON-like)
- Supports `insert`, `find`, `update`, `delete`
- Query operators: `$gt`, `$lt`, `$eq`, `$ne`, `$in`, etc.
- Pagination: `skip`, `limit`
- Sorting support
- Auto-generated `_id` for each document
- File-based persistence (JSON)
- Pluggable and extensible architecture

---

## 📂 Project Structure

MinquaDB/
├── minquadb/
│   ├── __init__.py
│   ├── core.py
│   ├── collection.py
│   ├── storage.py
├── test.py
├── minquadb.json      # Your local database file
└── README.md

---

## 🧑‍💻 Usage Example

```python
from minquadb.core import MinquaDB

db = MinquaDB()
db.create_collection("users")
users = db.get_collection("users")

# Insert
users.insert({"name": "Alice", "age": 25})

# Find with filter
print(users.find({"age": {"$gt": 20}}, sort="age", direction="asc", limit=1))

| Operator | Description           |
| -------- | --------------------- |
| `$gt`    | Greater than          |
| `$lt`    | Less than             |
| `$gte`   | Greater than or equal |
| `$lte`   | Less than or equal    |
| `$eq`    | Equal to              |
| `$ne`    | Not equal to          |
| `$in`    | In list               |
| `$nin`   | Not in list           |


📌 Methods
insert(doc)
Insert a document into the collection.

find(query, sort=None, direction='asc', limit=None, skip=0)
Find documents with optional sorting and pagination.

find_one(query)
Return the first matching document.

update(query, updates)
Update documents matching the query. Only $set supported.

delete(query)
Delete all matching documents.

🖼️ canvas() — Visualize Documents Nicely
The canvas() method provides a clean, human-readable JSON view of your query results.
-Prints the given list of documents (e.g., from find() or find_one()) in a prettified JSON format using indentation. It helps in quickly inspecting or debugging results during development.