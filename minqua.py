import argparse
import json
import re
from minquadb.storage import load_db, save_db
from minqua_shell import run_shell, parse_object, parse_args  # reuse from shell

db = load_db()

def main():
    parser = argparse.ArgumentParser(description="MinquaDB CLI")
    parser.add_argument('collection', nargs='?', help="Collection name")
    parser.add_argument('command', nargs='?', help="Command (find, insert, delete, update)")
    parser.add_argument('args', nargs='*', help="Arguments for the command")

    args = parser.parse_args()

    if not args.collection or not args.command:
        # No arguments: Launch interactive shell
        run_shell()
        return

    collection_name = args.collection
    command = args.command.lower()
    raw_args = " ".join(args.args)

    if collection_name not in db.collections:
        if command == "insert":
            db.create_collection(collection_name)
        else:
            print(f"Collection '{collection_name}' does not exist.")
            return

    collection = db.get_collection(collection_name)
    args_parts = parse_args(raw_args)

    if command == "find":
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
        print(json.dumps(results, indent=2))

    elif command == "insert":
        if len(args_parts) == 0:
            print("insert requires 1 argument: the document")
            return
        doc = parse_object(args_parts[0])
        collection.insert(doc)
        print("Document inserted.")

    elif command == "delete":
        if len(args_parts) == 0:
            print("delete requires 1 argument: the query")
            return
        query = parse_object(args_parts[0])
        collection.delete(query)
        print("Matching documents deleted.")

    elif command == "update":
        if len(args_parts) < 2:
            print("update requires 2 arguments: query and update document")
            return
        query = parse_object(args_parts[0])
        update_doc = parse_object(args_parts[1])
        updated_count = collection.update(query, update_doc)
        print(f"{updated_count} document(s) updated.")

    else:
        print(f"Unknown command '{command}'")

    save_db(db)

if __name__ == "__main__":
    main()
