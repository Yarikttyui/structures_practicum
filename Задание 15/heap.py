class MinHeap:
    def __init__(self):
        self._heap = []
        self._size = 0
    
    def _parent(self, i: int) -> int:
        return (i - 1) // 2
    
    def _left_child(self, i: int) -> int:
        return 2 * i + 1
    
    def _right_child(self, i: int) -> int:
        return 2 * i + 2
    
    def _swap(self, i: int, j: int):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]
    
    def _sift_up(self, i: int):
        while i > 0 and self._heap[self._parent(i)] > self._heap[i]:
            self._swap(i, self._parent(i))
            i = self._parent(i)
    
    def _sift_down(self, i: int):
        min_index = i
        
        left = self._left_child(i)
        if left < self._size and self._heap[left] < self._heap[min_index]:
            min_index = left
        
        right = self._right_child(i)
        if right < self._size and self._heap[right] < self._heap[min_index]:
            min_index = right
        
        if i != min_index:
            self._swap(i, min_index)
            self._sift_down(min_index)
    
    def insert(self, value):
        self._heap.append(value)
        self._size += 1
        self._sift_up(self._size - 1)
    
    def peek(self):
        if self._size == 0:
            raise IndexError("Куча пуста")
        return self._heap[0]
    
    def extract_min(self):
        if self._size == 0:
            raise IndexError("Куча пуста")
        
        result = self._heap[0]
        self._heap[0] = self._heap[self._size - 1]
        self._heap.pop()
        self._size -= 1
        
        if self._size > 0:
            self._sift_down(0)
        
        return result
    
    def decrease_key(self, i: int, new_value):
        if i >= self._size:
            raise IndexError("Индекс вне диапазона")
        if new_value > self._heap[i]:
            raise ValueError("Новое значение больше текущего")
        
        self._heap[i] = new_value
        self._sift_up(i)
    
    def delete(self, i: int):
        if i >= self._size:
            raise IndexError("Индекс вне диапазона")
        
        self._heap[i] = float('-inf')
        self._sift_up(i)
        self.extract_min()
    
    def is_empty(self) -> bool:
        return self._size == 0
    
    def size(self) -> int:
        return self._size
    
    def to_list(self) -> list:
        return self._heap.copy()
    
    @classmethod
    def heapify(cls, arr: list) -> 'MinHeap':
        heap = cls()
        heap._heap = arr.copy()
        heap._size = len(arr)
        
        for i in range((heap._size - 1) // 2, -1, -1):
            heap._sift_down(i)
        
        return heap
    
    def __len__(self) -> int:
        return self._size
    
    def __str__(self) -> str:
        return f"MinHeap({self._heap})"
    
    def __repr__(self) -> str:
        return self.__str__()


class MaxHeap:
    def __init__(self):
        self._heap = []
        self._size = 0
    
    def _parent(self, i: int) -> int:
        return (i - 1) // 2
    
    def _left_child(self, i: int) -> int:
        return 2 * i + 1
    
    def _right_child(self, i: int) -> int:
        return 2 * i + 2
    
    def _swap(self, i: int, j: int):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]
    
    def _sift_up(self, i: int):
        while i > 0 and self._heap[self._parent(i)] < self._heap[i]:
            self._swap(i, self._parent(i))
            i = self._parent(i)
    
    def _sift_down(self, i: int):
        max_index = i
        
        left = self._left_child(i)
        if left < self._size and self._heap[left] > self._heap[max_index]:
            max_index = left
        
        right = self._right_child(i)
        if right < self._size and self._heap[right] > self._heap[max_index]:
            max_index = right
        
        if i != max_index:
            self._swap(i, max_index)
            self._sift_down(max_index)
    
    def insert(self, value):
        self._heap.append(value)
        self._size += 1
        self._sift_up(self._size - 1)
    
    def peek(self):
        if self._size == 0:
            raise IndexError("Куча пуста")
        return self._heap[0]
    
    def extract_max(self):
        if self._size == 0:
            raise IndexError("Куча пуста")
        
        result = self._heap[0]
        self._heap[0] = self._heap[self._size - 1]
        self._heap.pop()
        self._size -= 1
        
        if self._size > 0:
            self._sift_down(0)
        
        return result
    
    def increase_key(self, i: int, new_value):
        if i >= self._size:
            raise IndexError("Индекс вне диапазона")
        if new_value < self._heap[i]:
            raise ValueError("Новое значение меньше текущего")
        
        self._heap[i] = new_value
        self._sift_up(i)
    
    def delete(self, i: int):
        if i >= self._size:
            raise IndexError("Индекс вне диапазона")
        
        self._heap[i] = float('inf')
        self._sift_up(i)
        self.extract_max()
    
    def is_empty(self) -> bool:
        return self._size == 0
    
    def size(self) -> int:
        return self._size
    
    def to_list(self) -> list:
        return self._heap.copy()
    
    @classmethod
    def heapify(cls, arr: list) -> 'MaxHeap':
        heap = cls()
        heap._heap = arr.copy()
        heap._size = len(arr)
        
        for i in range((heap._size - 1) // 2, -1, -1):
            heap._sift_down(i)
        
        return heap
    
    def __len__(self) -> int:
        return self._size
    
    def __str__(self) -> str:
        return f"MaxHeap({self._heap})"
    
    def __repr__(self) -> str:
        return self.__str__()


def heap_sort_asc(arr: list) -> list:
    heap = MaxHeap.heapify(arr)
    result = []
    
    while not heap.is_empty():
        result.append(heap.extract_max())
    
    return result[::-1]


def heap_sort_desc(arr: list) -> list:
    heap = MinHeap.heapify(arr)
    result = []
    
    while not heap.is_empty():
        result.append(heap.extract_min())
    
    return result[::-1]


def visualize_heap(heap_list: list, heap_type: str = "min"):
    if not heap_list:
        print("Пустая куча")
        return
    
    print(f"\n{heap_type.upper()}-куча: {heap_list}")
    
    height = 0
    n = len(heap_list)
    while (1 << height) <= n:
        height += 1
    
    print("\nДревовидное представление:")
    index = 0
    for level in range(height):
        nodes_in_level = 1 << level
        spacing = " " * (2 ** (height - level) - 1)
        between = " " * (2 ** (height - level + 1) - 1)
        
        line = spacing
        for _ in range(nodes_in_level):
            if index < n:
                line += f"{heap_list[index]:2}" + between
                index += 1
            else:
                break
        print(line)


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 15. Куча (Heap)")
    print("=" * 60)
    
    print("\n--- Min-Heap ---")
    min_heap = MinHeap()
    
    values = [45, 20, 14, 12, 31, 7, 11, 13, 7]
    print(f"Вставляем элементы: {values}")
    
    for v in values:
        min_heap.insert(v)
        print(f"  Вставили {v}: {min_heap.to_list()}")
    
    visualize_heap(min_heap.to_list(), "min")
    
    print("\n--- Max-Heap ---")
    max_heap = MaxHeap()
    
    for v in values:
        max_heap.insert(v)
    
    print(f"Элементы: {values}")
    visualize_heap(max_heap.to_list(), "max")
    
    print("\n--- Извлечение элементов ---")
    print("Min-Heap (извлекаем минимумы):")
    heap_copy = MinHeap.heapify(values)
    extracted = []
    while not heap_copy.is_empty():
        val = heap_copy.extract_min()
        extracted.append(val)
        print(f"  Извлекли {val}, осталось: {heap_copy.to_list()}")
    
    print(f"\nОтсортированная последовательность: {extracted}")
    
    print("\n--- Heapify (построение за O(n)) ---")
    arr = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
    print(f"Исходный массив: {arr}")
    
    min_h = MinHeap.heapify(arr)
    print(f"Min-Heap: {min_h.to_list()}")
    
    max_h = MaxHeap.heapify(arr)
    print(f"Max-Heap: {max_h.to_list()}")
    
    print("\n--- Heap Sort ---")
    unsorted = [64, 34, 25, 12, 22, 11, 90]
    print(f"Исходный массив: {unsorted}")
    print(f"По возрастанию:  {heap_sort_asc(unsorted)}")
    print(f"По убыванию:     {heap_sort_desc(unsorted)}")
    
    print("\n" + "=" * 60)
    print("Свойства кучи")
    print("=" * 60)
    print("""
    Куча - полное бинарное дерево в массиве:
    - parent(i) = (i-1) / 2
    - left(i)   = 2*i + 1  
    - right(i)  = 2*i + 2
    
    Min-Heap: родитель ≤ детей
    Max-Heap: родитель ≥ детей
    
    Операции:
    - insert:      O(log n)
    - extract:     O(log n)
    - peek:        O(1)
    - heapify:     O(n)
    - heap sort:   O(n log n)
    """)
