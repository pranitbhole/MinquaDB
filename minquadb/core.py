from .collection import Collection
class MinquaDB:
    def __init__(self):
        self.collections = {}
    
    def create_collection(self, name: str):
        if name not in self.collections:
            self.collections[name] = Collection()
    
    def get_collection(self, name : str) -> Collection:
        return self.collections.get(name)