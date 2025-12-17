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
