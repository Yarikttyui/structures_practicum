class HashTableChaining:
    
    def __init__(self, capacity: int = 16, load_factor: float = 0.75):
        self.capacity = capacity
        self.load_factor = load_factor
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]
    
    def _hash(self, key: str) -> int:
        p = 31
        m = self.capacity
        hash_value = 0
        p_pow = 1
        
        for char in key:
            hash_value = (hash_value + ord(char) * p_pow) % m
            p_pow = (p_pow * p) % m
        
        return hash_value
    
    def put(self, key: str, value) -> None:
        if self.size >= self.capacity * self.load_factor:
            self._rehash()
        
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))
        self.size += 1
    
    def get(self, key: str):
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        return None
    
    def remove(self, key: str) -> bool:
        index = self._hash(key)
        bucket = self.buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False
    
    def contains(self, key: str) -> bool:
        return self.get(key) is not None
    
    def _rehash(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)
    
    def __len__(self):
        return self.size
