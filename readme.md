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

📘 MinquaDB Command Reference
Welcome to the official command documentation for MinquaDB — a lightweight, document-oriented Python database inspired by MongoDB.

🧪 Core Commands
Method	Description	Example
insert(doc)	Add a document to the collection	users.insert({"name": "Alice", "age": 25})
find(query)	Find all matching documents	users.find({"age": {"$gt": 25}})
find_one(query)	Find first matching document	users.find_one({"name": "Bob"})
update(query, updates)	Update fields with $set	users.update({"name": "Bob"}, {"$set": {"age": 32}})
delete(query)	Delete all matching documents	users.delete({"age": {"$lt": 25}})
canvas(docs)	Nicely formats and prints a list of documents in readable JSON style.	users.canvas(results)
🔍 Query Operators
Operator	Meaning	Example
$gt	Greater than	{"age": {"$gt": 25}}
$lt	Less than	{"age": {"$lt": 30}}
$gte	Greater than or equal	{"age": {"$gte": 30}}
$lte	Less than or equal	{"age": {"$lte": 20}}
$eq	Equal to	{"name": {"$eq": "Alice"}}
$ne	Not equal to	{"name": {"$ne": "Bob"}}
$in	In list	{"age": {"$in": [25, 30, 35]}}
$nin	Not in list	{"age": {"$nin": [20, 22]}}
🔁 Sorting and Pagination
Use the following options with .find():

Parameter	Type	Description	Example
sort	str	Field to sort by	sort="age"
direction	'asc' or 'desc'	Sort direction	direction="desc"
limit	int	Limit number of results	limit=3
skip	int	Skip N results	skip=2
✅ Sorting Example
# Sort users by age ascending
users.find({}, sort="age", direction="asc")

✅ Pagination Example

# Skip first 2 and get next 3 users sorted by age
users.find({}, sort="age", direction="asc", skip=2, limit=3)

🧱 Collection Setup

| Method                    | Description                 | Example                              |
| ------------------------- | --------------------------- | ------------------------------------ |
| `create_collection(name)` | Creates a new collection    | `db.create_collection("users")`      |
| `get_collection(name)`    | Gets an existing collection | `users = db.get_collection("users")` |

💾 File Storage

| Method        | Description        | Example          |
| ------------- | ------------------ | ---------------- |
| `save_db(db)` | Saves DB to file   | `save_db(db)`    |
| `load_db()`   | Loads DB from file | `db = load_db()` |

📦 Project Roadmap (Planned Features)

| Feature                   | Status         |
| ------------------------- | -------------- |
| Sorting & pagination      | ✅ Done         |
| `$inc`, `$push` operators | 🔄 In Progress |
| Field projections         | ⏳ Planned      |
| Indexing                  | ⏳ Planned      |
| REST API (FastAPI)        | ⏳ Planned      |
| Cloud storage support     | ⏳ Planned      |
