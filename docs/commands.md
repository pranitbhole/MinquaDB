# 📘 MinquaDB Command Reference

Welcome to the official command documentation for **MinquaDB** — a lightweight, document-oriented Python database inspired by MongoDB.

---

## 🧪 Core Commands

| Method | Description | Example |
|--------|-------------|---------|
| `insert(doc)` | Add a document to the collection | `users.insert({"name": "Alice", "age": 25})` |
| `find(query)` | Find all matching documents | `users.find({"age": {"$gt": 25}})` |
| `find_one(query)` | Find first matching document | `users.find_one({"name": "Bob"})` |
| `update(query, updates)` | Update fields with `$set` | `users.update({"name": "Bob"}, {"$set": {"age": 32}})` |
| `delete(query)` | Delete all matching documents | `users.delete({"age": {"$lt": 25}})` |
| `canvas(docs)` | Nicely formats and prints a list of documents in readable JSON style. | `users.canvas(results)`|

---

## 🔍 Query Operators

| Operator | Meaning | Example |
|----------|---------|---------|
| `$gt` | Greater than | `{"age": {"$gt": 25}}` |
| `$lt` | Less than | `{"age": {"$lt": 30}}` |
| `$gte` | Greater than or equal | `{"age": {"$gte": 30}}` |
| `$lte` | Less than or equal | `{"age": {"$lte": 20}}` |
| `$eq` | Equal to | `{"name": {"$eq": "Alice"}}` |
| `$ne` | Not equal to | `{"name": {"$ne": "Bob"}}` |
| `$in` | In list | `{"age": {"$in": [25, 30, 35]}}` |
| `$nin` | Not in list | `{"age": {"$nin": [20, 22]}}` |

---

## 🔁 Sorting and Pagination

Use the following options with `.find()`:

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `sort` | `str` | Field to sort by | `sort="age"` |
| `direction` | `'asc'` or `'desc'` | Sort direction | `direction="desc"` |
| `limit` | `int` | Limit number of results | `limit=3` |
| `skip` | `int` | Skip N results | `skip=2` |

---

### ✅ Sorting Example

```python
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



