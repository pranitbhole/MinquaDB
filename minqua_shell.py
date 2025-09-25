import json
import re
from minquadb.storage import load_db, save_db

db = load_db()

def parse_object(string):
    """Convert shell-style JS-like object to valid JSON."""
    try:
        string = string.strip()
        if not string:
            return {}

        if not string.startswith("{"):
            string = "{" + string + "}"
        string = re.sub(r"(\w+):", r'"\1":', string.replace("'", '"'))
        return json.loads(string)
    except Exception as e:
        print(f"Invalid object syntax: {e}")
        return {}

def parse_args(args_str):
    """Parse comma-separated JS-like args: {query}, {projection}, options"""
    parts = []
    depth = 0
    current = ""
    for c in args_str:
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        if c == ',' and depth == 0:
            parts.append(current.strip())
            current = ""
        else:
            current += c
    if current.strip():
        parts.append(current.strip())
    return parts

def run_shell():
    print("MinquaDB Shell - type 'exit' or 'quit' to leave.")
    print("Examples:")
    print("  db.users.insert({ name: 'Alice', age: 25 })")
    print("  db.users.find({ age: { $gt: 20 } }, { name: 1 }).canvas()")
    print("  db.users.delete({ name: 'Bob' })")
    print("  db.users.update({ name: 'Bob' }, { $set: { age: 31 } })")
    print()

    while True:
        try:
            command = input("minqua> ").strip()
            if command.lower() in ['exit', 'quit']:
                break
            if not command.startswith("db."):
                print("Commands must start with 'db.'")
                continue

            canvas_output = False
            if command.endswith(".canvas()"):
                canvas_output = True
                command = command[:-9].strip()

            m = re.match(r"db\.([a-zA-Z_][\w]*)\.([a-zA-Z_][\w]*)\((.*)\)", command)
            if not m:
                print("Invalid command syntax.")
                continue

            collection_name = m.group(1)
            method = m.group(2)
            args_str = m.group(3).strip()

            if collection_name not in db.collections:
                if method == "insert":
                    db.create_collection(collection_name)
                else:
                    print(f"Collection '{collection_name}' does not exist.")
                    continue

            collection = db.get_collection(collection_name)
            args_parts = parse_args(args_str)

            if method == "find":
                query = parse_object(args_parts[0]) if len(args_parts) > 0 else {}
                projection = parse_object(args_parts[1]) if len(args_parts) > 1 else None
                options = parse_object(args_parts[2]) if len(args_parts) > 2 else {}

                results = collection.find(
                    query,
                    projection=projection,
                    sort=options.get("sort"),
                    direction=options.get("direction", "asc"),
                    limit=options.get("limit"),
                    skip=options.get("skip", 0)
                )
                if canvas_output:
                    collection.canvas(results)
                else:
                    print(json.dumps(results, indent=2))

            elif method == "insert":
                if len(args_parts) == 0:
                    print("insert() requires 1 argument: the document")
                    continue
                doc = parse_object(args_parts[0])
                collection.insert(doc)
                print("Document inserted.")

            elif method == "delete":
                if len(args_parts) == 0:
                    print("delete() requires 1 argument: the query")
                    continue
                query = parse_object(args_parts[0])
                collection.delete(query)
                print("Matching documents deleted.")

            elif method == "update":
                if len(args_parts) < 2:
                    print("update() requires 2 arguments: query and update document")
                    continue
                query = parse_object(args_parts[0])
                update_doc = parse_object(args_parts[1])
                updated_count = collection.update(query, update_doc)
                print(f"{updated_count} document(s) updated.")

            else:
                print(f"Unknown method '{method}'")

        except KeyboardInterrupt:
            print("\nExiting MinquaDB Shell.")
            break
        except Exception as e:
            print(f"Error: {e}")

    save_db(db)
    print("Goodbye!")

if __name__ == "__main__":
    run_shell()
