class CircularArrayQueue:
    
    def __init__(self, initial_capacity: int = 8):
        self.data = [None] * initial_capacity
        self.capacity = initial_capacity
        self.head = 0
        self.tail = 0
        self.size = 0
    
    def enqueue(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        
        value = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty queue")
        return self.data[self.head]
    
    def is_empty(self) -> bool:
        return self.size == 0
    
    def _resize(self, new_capacity: int):
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[(self.head + i) % self.capacity]
        self.data = new_data
        self.head = 0
        self.tail = self.size
        self.capacity = new_capacity
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        elements = []
        for i in range(self.size):
            elements.append(str(self.data[(self.head + i) % self.capacity]))
        return f"Queue([{', '.join(elements)}]) <- back, front ->"
    
    def visualize(self):
        result = []
        for i in range(self.capacity):
            if self.size > 0 and self._is_in_range(i):
                val = str(self.data[i])
            else:
                val = "_"
            
            markers = ""
            if i == self.head and self.size > 0:
                markers += "H"
            if i == self.tail:
                markers += "T"
            
            if markers:
                val = f"[{val}]{markers}"
            else:
                val = f"[{val}]"
            result.append(val)
        
        return " ".join(result)
    
    def _is_in_range(self, index):
        if self.size == 0:
            return False
        if self.head < self.tail:
            return self.head <= index < self.tail
        else:
            return index >= self.head or index < self.tail


class TwoStackQueue:
    
    def __init__(self):
        self.stack_in = []
        self.stack_out = []
    
    def enqueue(self, value):
        self.stack_in.append(value)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        
        return self.stack_out.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty queue")
        
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        
        return self.stack_out[-1]
    
    def is_empty(self) -> bool:
        return len(self.stack_in) == 0 and len(self.stack_out) == 0
    
    def __len__(self):
        return len(self.stack_in) + len(self.stack_out)
    
    def __str__(self):
        out_reversed = list(reversed(self.stack_out))
        all_elements = out_reversed + self.stack_in
        return f"TwoStackQueue([{', '.join(map(str, all_elements))}]) <- back, front ->"
    
    def visualize(self):
        return f"stack_in: {self.stack_in}, stack_out: {self.stack_out}"


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 6. Очередь")
    print("=" * 60)
    
    print("\n--- Очередь на циклическом массиве ---")
    queue = CircularArrayQueue(4)
    print(f"Пустая очередь: {queue}")
    print(f"Внутреннее состояние: {queue.visualize()}")
    
    print("\nДобавляем элементы:")
    for i in range(1, 5):
        queue.enqueue(i * 10)
        print(f"  enqueue({i * 10}): {queue.visualize()}")
    
    print("\nИзвлекаем 2 элемента:")
    for _ in range(2):
        val = queue.dequeue()
        print(f"  dequeue() = {val}: {queue.visualize()}")
    
    print("\nДобавляем ещё элементы (циклическое использование):")
    for i in range(5, 7):
        queue.enqueue(i * 10)
        print(f"  enqueue({i * 10}): {queue.visualize()}")
    
    print("\nДобавляем элемент, вызывающий расширение:")
    queue.enqueue(70)
    print(f"  enqueue(70): {queue.visualize()}")
    print(f"  Очередь: {queue}")
    
    print("\n" + "=" * 60)
    print("--- Очередь на двух стеках ---")
    print("=" * 60)
    
    queue2 = TwoStackQueue()
    print(f"Пустая очередь: {queue2}")
    
    print("\nДобавляем элементы:")
    for i in range(1, 6):
        queue2.enqueue(i * 10)
        print(f"  enqueue({i * 10}): {queue2.visualize()}")
    
    print("\nИзвлекаем 2 элемента:")
    for _ in range(2):
        val = queue2.dequeue()
        print(f"  dequeue() = {val}: {queue2.visualize()}")
    
    print("\nДобавляем ещё элементы:")
    queue2.enqueue(60)
    print(f"  enqueue(60): {queue2.visualize()}")
    
    print("\nИзвлекаем все элементы:")
    while not queue2.is_empty():
        val = queue2.dequeue()
        print(f"  dequeue() = {val}: {queue2.visualize()}")
    
    print("\n" + "=" * 60)
    print("Сравнение реализаций очереди")
    print("=" * 60)
    print("""
    | Реализация          | enqueue | dequeue | Особенности              |
    |---------------------|---------|---------|--------------------------|
    | Циклический массив  | O(1)*   | O(1)    | Эффективное использование|
    | Два стека           | O(1)    | O(1)*   | Простая реализация       |
    
    * - амортизированно
    
    Очередь на двух стеках:
    - Каждый элемент максимум дважды перекладывается
    - Амортизированная стоимость dequeue: O(1)
    """)
