# app/cache.py
class SemanticCache:
    def __init__(self, redis_url: str = "", threshold: float = 0.92):
        self.store = {}

    async def get(self, query: str):
        return self.store.get(query)

    async def set(self, query: str, response: str, ttl: int = 3600):
        self.store[query] = response