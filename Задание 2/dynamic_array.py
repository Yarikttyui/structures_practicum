import time
from static_array import StaticArray


class DynamicArray:
    
    def __init__(self, initial_capacity: int = 4):
        self.capacity = initial_capacity
        self.data = [None] * initial_capacity
        self.size = 0
    
    def _resize(self, new_capacity: int):
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
        self.capacity = new_capacity
    
    def pushBack(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        self.data[self.size] = value
        self.size += 1
    
    def pushFront(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        for i in range(self.size, 0, -1):
            self.data[i] = self.data[i - 1]
        self.data[0] = value
        self.size += 1
    
    def insert(self, index: int, value):
        if index < 0 or index > self.size:
            raise IndexError("Index out of range")
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]
        self.data[index] = value
        self.size += 1
    
    def remove(self, index: int):
        if index < 0 or index >= self.size:
            raise IndexError("Index out of range")
        removed_value = self.data[index]
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        
        if self.size > 0 and self.size <= self.capacity // 4:
            self._resize(self.capacity // 2)
        
        return removed_value
    
    def find(self, value) -> int:
        for i in range(self.size):
            if self.data[i] == value:
                return i
        return -1
    
    def get(self, index: int):
        if 0 <= index < self.size:
            return self.data[index]
        raise IndexError("Index out of range")
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        return f"DynamicArray({self.data[:self.size]}, capacity={self.capacity})"


def benchmark_insertion(n: int = 100000):
    print(f"\n{'=' * 60}")
    print(f"Сравнение вставки {n} элементов")
    print("=" * 60)
    
    dynamic_arr = DynamicArray()
    start_time = time.perf_counter()
    for i in range(n):
        dynamic_arr.pushBack(i)
    dynamic_time = time.perf_counter() - start_time
    print(f"\nДинамический массив:")
    print(f"  Время: {dynamic_time:.4f} сек")
    print(f"  Конечная емкость: {dynamic_arr.capacity}")
    print(f"  Размер: {len(dynamic_arr)}")
    
    static_arr = StaticArray(n)
    start_time = time.perf_counter()
    for i in range(n):
        static_arr.pushBack(i)
    static_time = time.perf_counter() - start_time
    print(f"\nСтатический массив (с заранее выделенной памятью):")
    print(f"  Время: {static_time:.4f} сек")
    print(f"  Емкость: {static_arr.capacity}")
    print(f"  Размер: {len(static_arr)}")
    
    print(f"\n{'=' * 60}")
    print("Анализ результатов:")
    print("=" * 60)
    print(f"""
    Статический массив быстрее, когда размер известен заранее,
    так как не требуется перевыделение памяти.
    
    Динамический массив удобнее, когда размер неизвестен.
    Амортизированная стоимость pushBack: O(1)
    
    Стратегия удвоения (×2) оптимальна:
    - Слишком малый коэффициент: частые перевыделения
    - Слишком большой: трата памяти
    """)


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 2. Динамический массив")
    print("=" * 60)
    
    arr = DynamicArray()
    print(f"\nНачальное состояние: {arr}")
    
    print("\n--- Автоматическое расширение (стратегия ×2) ---")
    for i in range(1, 10):
        arr.pushBack(i * 10)
        print(f"pushBack({i * 10}): size={arr.size}, capacity={arr.capacity}")
    
    print(f"\nМассив: {arr}")
    
    print("\n--- Удаление с автоматическим сжатием ---")
    while arr.size > 2:
        removed = arr.remove(0)
        print(f"remove(0)={removed}: size={arr.size}, capacity={arr.capacity}")
    
    benchmark_insertion(100000)
