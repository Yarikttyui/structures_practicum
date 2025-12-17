from heap import MinHeap


class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._size = 0
        self._counter = 0
    
    def enqueue(self, item, priority: int = 0):
        entry = (priority, self._counter, item)
        self._heap.append(entry)
        self._size += 1
        self._counter += 1
        self._sift_up(self._size - 1)
    
    def _sift_up(self, i: int):
        while i > 0:
            parent = (i - 1) // 2
            if self._heap[parent][0] > self._heap[i][0]:
                self._heap[parent], self._heap[i] = self._heap[i], self._heap[parent]
                i = parent
            else:
                break
    
    def _sift_down(self, i: int):
        while True:
            min_idx = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            if left < self._size and self._heap[left][0] < self._heap[min_idx][0]:
                min_idx = left
            if right < self._size and self._heap[right][0] < self._heap[min_idx][0]:
                min_idx = right
            
            if min_idx != i:
                self._heap[i], self._heap[min_idx] = self._heap[min_idx], self._heap[i]
                i = min_idx
            else:
                break
    
    def dequeue(self):
        if self._size == 0:
            raise IndexError("Очередь пуста")
        
        result = self._heap[0]
        self._heap[0] = self._heap[self._size - 1]
        self._heap.pop()
        self._size -= 1
        
        if self._size > 0:
            self._sift_down(0)
        
        return result[2]
    
    def peek(self):
        if self._size == 0:
            raise IndexError("Очередь пуста")
        return self._heap[0][2]
    
    def peek_with_priority(self) -> tuple:
        if self._size == 0:
            raise IndexError("Очередь пуста")
        entry = self._heap[0]
        return (entry[2], entry[0])
    
    def is_empty(self) -> bool:
        return self._size == 0
    
    def size(self) -> int:
        return self._size
    
    def __len__(self) -> int:
        return self._size
    
    def __str__(self) -> str:
        items = [(entry[2], entry[0]) for entry in sorted(self._heap)]
        return f"PriorityQueue({items})"


class MaxPriorityQueue:
    def __init__(self):
        self._heap = []
        self._size = 0
        self._counter = 0
    
    def enqueue(self, item, priority: int = 0):
        entry = (-priority, self._counter, item)
        self._heap.append(entry)
        self._size += 1
        self._counter += 1
        self._sift_up(self._size - 1)
    
    def _sift_up(self, i: int):
        while i > 0:
            parent = (i - 1) // 2
            if self._heap[parent][0] > self._heap[i][0]:
                self._heap[parent], self._heap[i] = self._heap[i], self._heap[parent]
                i = parent
            else:
                break
    
    def _sift_down(self, i: int):
        while True:
            min_idx = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            if left < self._size and self._heap[left][0] < self._heap[min_idx][0]:
                min_idx = left
            if right < self._size and self._heap[right][0] < self._heap[min_idx][0]:
                min_idx = right
            
            if min_idx != i:
                self._heap[i], self._heap[min_idx] = self._heap[min_idx], self._heap[i]
                i = min_idx
            else:
                break
    
    def dequeue(self):
        if self._size == 0:
            raise IndexError("Очередь пуста")
        
        result = self._heap[0]
        self._heap[0] = self._heap[self._size - 1]
        self._heap.pop()
        self._size -= 1
        
        if self._size > 0:
            self._sift_down(0)
        
        return result[2]
    
    def peek(self):
        if self._size == 0:
            raise IndexError("Очередь пуста")
        return self._heap[0][2]
    
    def is_empty(self) -> bool:
        return self._size == 0
    
    def size(self) -> int:
        return self._size


class Task:
    def __init__(self, name: str, priority: int, duration: int = 1):
        self.name = name
        self.priority = priority
        self.duration = duration
    
    def __str__(self) -> str:
        return f"Task('{self.name}', priority={self.priority}, duration={self.duration})"
    
    def __repr__(self) -> str:
        return self.__str__()


class TaskScheduler:
    def __init__(self):
        self._queue = PriorityQueue()
        self._completed = []
        self._current_time = 0
    
    def add_task(self, task: Task):
        self._queue.enqueue(task, task.priority)
        print(f"[{self._current_time:3}] Добавлена: {task}")
    
    def run(self, time_steps: int = None):
        steps = 0
        
        while not self._queue.is_empty():
            task = self._queue.dequeue()
            
            print(f"[{self._current_time:3}] Выполняется: {task.name}")
            
            for _ in range(task.duration):
                self._current_time += 1
                steps += 1
                
                if time_steps and steps >= time_steps:
                    task.duration -= steps
                    if task.duration > 0:
                        self._queue.enqueue(task, task.priority)
                    else:
                        self._completed.append(task)
                    return
            
            self._completed.append(task)
            print(f"[{self._current_time:3}] Завершена: {task.name}")
    
    def get_completed(self) -> list:
        return self._completed
    
    def pending_count(self) -> int:
        return self._queue.size()


def dijkstra_demo():
    print("\n--- Алгоритм Дейкстры с PriorityQueue ---")
    
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': []
    }
    
    start = 'A'
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    
    pq = PriorityQueue()
    pq.enqueue(start, 0)
    
    visited = set()
    
    while not pq.is_empty():
        current = pq.dequeue()
        
        if current in visited:
            continue
        visited.add(current)
        
        for neighbor, weight in graph[current]:
            distance = distances[current] + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current
                pq.enqueue(neighbor, distance)
    
    print("\nКратчайшие расстояния от A:")
    for node, dist in sorted(distances.items()):
        path = []
        current = node
        while current:
            path.append(current)
            current = previous[current]
        path_str = " -> ".join(reversed(path))
        print(f"  {node}: {dist} ({path_str})")


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 16. Очередь с приоритетом (Priority Queue)")
    print("=" * 60)
    
    print("\n--- Базовая очередь с приоритетом ---")
    pq = PriorityQueue()
    
    items = [
        ("Задача A", 3),
        ("Задача B", 1),
        ("Задача C", 2),
        ("Задача D", 1),
        ("Задача E", 5),
    ]
    
    print("Добавляем элементы:")
    for item, priority in items:
        pq.enqueue(item, priority)
        print(f"  enqueue('{item}', priority={priority})")
    
    print(f"\nОчередь: {pq}")
    
    print("\nИзвлекаем элементы:")
    while not pq.is_empty():
        item = pq.dequeue()
        print(f"  dequeue() -> '{item}'")
    
    print("\n--- Планировщик задач ---")
    scheduler = TaskScheduler()
    
    tasks = [
        Task("Критическое обновление", priority=1, duration=2),
        Task("Обработка данных", priority=3, duration=3),
        Task("Отправка отчета", priority=2, duration=1),
        Task("Резервное копирование", priority=5, duration=4),
        Task("Проверка системы", priority=1, duration=1),
    ]
    
    for task in tasks:
        scheduler.add_task(task)
    
    print("\nЗапуск планировщика:")
    scheduler.run()
    
    print(f"\nВсего выполнено задач: {len(scheduler.get_completed())}")
    
    dijkstra_demo()
    
    print("\n" + "=" * 60)
    print("Свойства очереди с приоритетом")
    print("=" * 60)
    print("""
    Реализация на основе бинарной кучи (heap):
    
    - enqueue(item, priority): O(log n)
    - dequeue():               O(log n)
    - peek():                  O(1)
    
    Применения:
    - Алгоритм Дейкстры
    - Планирование задач
    - Алгоритм Хаффмана
    - Поиск A*
    """)
