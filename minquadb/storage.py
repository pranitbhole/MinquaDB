import json
from .core import MinquaDB
from .collection import Collection

def save_db(db: MinquaDB , filepath = "minquadb.json"):
    data = {name : coll.documents for name, coll in db.collections.items()}
    with open(filepath, "w") as f:
        json.dump(data, f ,indent=4)

def load_db(filepath = "minquadb.json")-> MinquaDB:
    db = MinquaDB()
    try:
        with open(filepath, "r") as f:
            data = json.load(f)
            for name , docs in data.items():
                db.create_collection(name)
                for doc in docs:
                    db.get_collection(name).insert(doc)
    except FileNotFoundError:
        pass # New DB
    return db
