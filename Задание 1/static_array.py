class StaticArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data = [None] * capacity
        self.size = 0
    
    def pushBack(self, value) -> bool:
        if self.size >= self.capacity:
            return False
        self.data[self.size] = value
        self.size += 1
        return True
    
    def pushFront(self, value) -> bool:
        if self.size >= self.capacity:
            return False
        for i in range(self.size, 0, -1):
            self.data[i] = self.data[i - 1]
        self.data[0] = value
        self.size += 1
        return True
    
    def insert(self, index: int, value) -> bool:
        if self.size >= self.capacity or index < 0 or index > self.size:
            return False
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]
        self.data[index] = value
        self.size += 1
        return True
    
    def remove(self, index: int):
        if index < 0 or index >= self.size:
            return None
        removed_value = self.data[index]
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        return removed_value
    
    def find(self, value) -> int:
        for i in range(self.size):
            if self.data[i] == value:
                return i
        return -1
    
    def get(self, index: int):
        if 0 <= index < self.size:
            return self.data[index]
        return None
    
    def __str__(self):
        return f"StaticArray({self.data[:self.size]})"
    
    def __len__(self):
        return self.size


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 1. Статический массив")
    print("=" * 60)
    
    arr = StaticArray(10)
    print(f"\nСоздан массив с емкостью 10: {arr}")
    
    print("\n--- pushBack (добавление в конец) - O(1) ---")
    for i in range(1, 6):
        arr.pushBack(i * 10)
        print(f"pushBack({i * 10}): {arr}")
    
    print("\n--- pushFront (добавление в начало) - O(n) ---")
    arr.pushFront(5)
    print(f"pushFront(5): {arr}")
    arr.pushFront(1)
    print(f"pushFront(1): {arr}")
    
    print("\n--- insert (вставка по индексу) - O(n) ---")
    arr.insert(3, 999)
    print(f"insert(3, 999): {arr}")
    
    print("\n--- find (поиск) - O(n) ---")
    print(f"find(30): индекс = {arr.find(30)}")
    print(f"find(999): индекс = {arr.find(999)}")
    print(f"find(100): индекс = {arr.find(100)}")
    
    print("\n--- remove (удаление) - O(n) ---")
    removed = arr.remove(3)
    print(f"remove(3): удалено {removed}, массив: {arr}")
    
    print("\n--- get (доступ по индексу) - O(1) ---")
    print(f"get(0): {arr.get(0)}")
    print(f"get(2): {arr.get(2)}")
    
    print("\n" + "=" * 60)
    print("Оценка трудоемкости операций:")
    print("=" * 60)
    print("""
    | Операция    | Трудоемкость | Описание                        |
    |-------------|--------------|----------------------------------|
    | pushBack    | O(1)         | Добавление в конец               |
    | pushFront   | O(n)         | Сдвиг всех элементов вправо      |
    | insert      | O(n)         | Сдвиг элементов от индекса       |
    | remove      | O(n)         | Сдвиг элементов влево            |
    | find        | O(n)         | Линейный поиск                   |
    | get         | O(1)         | Прямой доступ по индексу         |
    """)
