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
    
    def visualize(self) -> str:
        lines = []
        lines.append(f"HashTable (size={self.size}, capacity={self.capacity})")
        lines.append("-" * 50)
        
        for i, bucket in enumerate(self.buckets):
            if bucket:
                items = ", ".join([f"'{k}': {v}" for k, v in bucket])
                lines.append(f"[{i:2d}]: {items}")
            else:
                lines.append(f"[{i:2d}]: (пусто)")
        
        return "\n".join(lines)
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        items = []
        for bucket in self.buckets:
            for k, v in bucket:
                items.append(f"'{k}': {v}")
        return "{" + ", ".join(items) + "}"


class HashTableOpenAddressing:
    
    DELETED = object()
    
    def __init__(self, capacity: int = 16, load_factor: float = 0.5):
        self.capacity = capacity
        self.load_factor = load_factor
        self.size = 0
        self.keys = [None] * capacity
        self.values = [None] * capacity
    
    def _hash(self, key: str) -> int:
        p = 31
        hash_value = 0
        p_pow = 1
        
        for char in key:
            hash_value = (hash_value + ord(char) * p_pow)
            p_pow = p_pow * p
        
        return hash_value % self.capacity
    
    def _probe(self, index: int, step: int) -> int:
        return (index + step) % self.capacity
    
    def put(self, key: str, value) -> None:
        if self.size >= self.capacity * self.load_factor:
            self._rehash()
        
        index = self._hash(key)
        first_deleted = -1
        
        for step in range(self.capacity):
            probe_index = self._probe(index, step)
            
            if self.keys[probe_index] is None:
                if first_deleted != -1:
                    probe_index = first_deleted
                self.keys[probe_index] = key
                self.values[probe_index] = value
                self.size += 1
                return
            
            if self.keys[probe_index] is self.DELETED:
                if first_deleted == -1:
                    first_deleted = probe_index
                continue
            
            if self.keys[probe_index] == key:
                self.values[probe_index] = value
                return
        
        if first_deleted != -1:
            self.keys[first_deleted] = key
            self.values[first_deleted] = value
            self.size += 1
    
    def get(self, key: str):
        index = self._hash(key)
        
        for step in range(self.capacity):
            probe_index = self._probe(index, step)
            
            if self.keys[probe_index] is None:
                return None
            
            if self.keys[probe_index] is not self.DELETED and self.keys[probe_index] == key:
                return self.values[probe_index]
        
        return None
    
    def remove(self, key: str) -> bool:
        index = self._hash(key)
        
        for step in range(self.capacity):
            probe_index = self._probe(index, step)
            
            if self.keys[probe_index] is None:
                return False
            
            if self.keys[probe_index] is not self.DELETED and self.keys[probe_index] == key:
                self.keys[probe_index] = self.DELETED
                self.values[probe_index] = None
                self.size -= 1
                return True
        
        return False
    
    def _rehash(self):
        old_keys = self.keys
        old_values = self.values
        
        self.capacity *= 2
        self.keys = [None] * self.capacity
        self.values = [None] * self.capacity
        self.size = 0
        
        for i in range(len(old_keys)):
            if old_keys[i] is not None and old_keys[i] is not self.DELETED:
                self.put(old_keys[i], old_values[i])
    
    def visualize(self) -> str:
        lines = []
        lines.append(f"HashTable OpenAddr (size={self.size}, capacity={self.capacity})")
        lines.append("-" * 50)
        
        for i in range(self.capacity):
            if self.keys[i] is None:
                lines.append(f"[{i:2d}]: (пусто)")
            elif self.keys[i] is self.DELETED:
                lines.append(f"[{i:2d}]: (удалено)")
            else:
                lines.append(f"[{i:2d}]: '{self.keys[i]}': {self.values[i]}")
        
        return "\n".join(lines)
    
    def __len__(self):
        return self.size


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 8. Своя хэш-таблица")
    print("=" * 60)
    
    print("\n--- Хэш-таблица с цепочками ---")
    ht = HashTableChaining(capacity=8)
    
    words = ["apple", "banana", "cherry", "date", "elderberry", 
             "fig", "grape", "honeydew", "kiwi", "lemon"]
    
    print("\nДобавление элементов:")
    for i, word in enumerate(words):
        ht.put(word, i * 10)
        print(f"  put('{word}', {i * 10})")
    
    print("\n" + ht.visualize())
    
    print("\nПоиск элементов:")
    for word in ["apple", "cherry", "mango"]:
        value = ht.get(word)
        print(f"  get('{word}'): {value}")
    
    print("\nУдаление элемента:")
    ht.remove("cherry")
    print(f"  remove('cherry')")
    print(f"  get('cherry'): {ht.get('cherry')}")
    
    print("\n" + "=" * 60)
    print("--- Хэш-таблица с открытой адресацией ---")
    print("=" * 60)
    
    ht2 = HashTableOpenAddressing(capacity=8)
    
    print("\nДобавление элементов:")
    for i, word in enumerate(words[:5]):
        ht2.put(word, i * 100)
        print(f"  put('{word}', {i * 100})")
    
    print("\n" + ht2.visualize())
    
    print("\nУдаление и повторная вставка:")
    ht2.remove("banana")
    print("  remove('banana')")
    print(ht2.visualize())
    
    ht2.put("blueberry", 999)
    print("  put('blueberry', 999)")
    print(ht2.visualize())
    
    print("\n" + "=" * 60)
    print("Сравнение методов разрешения коллизий")
    print("=" * 60)
    print("""
    | Метод              | Память       | Вставка  | Поиск    | Удаление |
    |--------------------|--------------|----------|----------|----------|
    | Цепочки            | Доп. память  | O(1)*    | O(1)*    | O(1)*    |
    | Открытая адресация | Компактно    | O(1)*    | O(1)*    | O(1)*    |
    
    * - в среднем случае при хорошей хэш-функции
    
    Цепочки:
    + Простая реализация
    + Нет проблем с удалением
    - Дополнительная память на указатели
    
    Открытая адресация:
    + Компактное хранение
    + Лучше кэш-локальность
    - Кластеризация
    - Нужен маркер удаления
    """)
