import uuid
import json

class Collection:
    def __init__(self):
        self.documents = []

    def insert(self, doc: dict):
        if "_id" not in doc:
            doc["_id"] = str(uuid.uuid4())
        self.documents.append(doc)

        
    def find(self, query: dict, sort=None, direction="asc", limit=None, skip=0, projection=None):
        def match_condition(field_value, condition):
            if isinstance(condition, dict):
                for op, val in condition.items():
                    if op == "$gt" and not (field_value > val): return False
                    if op == "$lt" and not (field_value < val): return False
                    if op == "$gte" and not (field_value >= val): return False
                    if op == "$lte" and not (field_value <= val): return False
                    if op == "$eq" and not (field_value == val): return False
                    if op == "$ne" and not (field_value != val): return False
                    if op == "$in" and not (field_value in val): return False
                    if op == "$nin" and not (field_value not in val): return False
                return True
            else:
                return field_value == condition

        result = []
        for doc in self.documents:
            if all(match_condition(doc.get(k), v) for k, v in query.items()):
                result.append(doc)

        # Sorting
        if sort:
            result.sort(key=lambda x: x.get(sort), reverse=(direction == "desc"))

        # Pagination
        if skip:
            result = result[skip:]
        if limit:
            result = result[:limit]

        # Projection
        if projection:
         result = [{k: doc[k] for k in projection if k in doc} for doc in result]


        return result
    
    def delete(self, query : dict):
        self.documents = [doc for doc in self.documents if not all(doc.get(k) == v for k, v in query.items())]
    
    def canvas(self, docs):
        """Display documents in a nicely formatted JSON style."""
        print(json.dumps(docs, indent=4))