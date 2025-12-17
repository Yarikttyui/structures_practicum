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
