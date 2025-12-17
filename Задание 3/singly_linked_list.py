import time


class Node:
    
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def insertFront(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self.size += 1
    
    def insertBack(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    
    def removeByValue(self, value) -> bool:
        if self.head is None:
            return False
        
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return True
        
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                if current.next == self.tail:
                    self.tail = current
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        
        return False
    
    def find(self, value) -> Node:
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None
    
    def contains(self, value) -> bool:
        return self.find(value) is not None
    
    def reverse(self):
        if self.head is None or self.head.next is None:
            return
        
        self.tail = self.head
        
        prev = None
        current = self.head
        
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        self.head = prev
    
    def get(self, index: int):
        if index < 0 or index >= self.size:
            return None
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        elements = []
        current = self.head
        while current is not None:
            elements.append(str(current.value))
            current = current.next
        return "SinglyLinkedList([" + " -> ".join(elements) + "])"
    
    def to_list(self) -> list:
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


def compare_with_array():
    n = 10000
    
    print(f"\n{'=' * 60}")
    print(f"Сравнение односвязного списка с массивом")
    print(f"Количество операций: {n}")
    print("=" * 60)
    
    print("\n--- Вставка в начало ---")
    
    lst = SinglyLinkedList()
    start = time.perf_counter()
    for i in range(n):
        lst.insertFront(i)
    list_time = time.perf_counter() - start
    print(f"Односвязный список: {list_time:.6f} сек")
    
    arr = []
    start = time.perf_counter()
    for i in range(n):
        arr.insert(0, i)
    arr_time = time.perf_counter() - start
    print(f"Python list (insert(0)): {arr_time:.6f} сек")
    print(f"Список быстрее в {arr_time/list_time:.1f} раз")
    
    print("\n--- Вставка в конец ---")
    
    lst2 = SinglyLinkedList()
    start = time.perf_counter()
    for i in range(n):
        lst2.insertBack(i)
    list_time = time.perf_counter() - start
    print(f"Односвязный список: {list_time:.6f} сек")
    
    arr2 = []
    start = time.perf_counter()
    for i in range(n):
        arr2.append(i)
    arr_time = time.perf_counter() - start
    print(f"Python list (append): {arr_time:.6f} сек")


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 3. Односвязный список")
    print("=" * 60)
    
    lst = SinglyLinkedList()
    
    print("\n--- Вставка в конец (insertBack) ---")
    for i in range(1, 6):
        lst.insertBack(i * 10)
        print(f"insertBack({i * 10}): {lst}")
    
    print("\n--- Вставка в начало (insertFront) ---")
    lst.insertFront(5)
    print(f"insertFront(5): {lst}")
    
    print("\n--- Поиск (find) ---")
    node = lst.find(30)
    print(f"find(30): {'Найдено' if node else 'Не найдено'}")
    print(f"find(100): {'Найдено' if lst.find(100) else 'Не найдено'}")
    
    print("\n--- Удаление по значению (removeByValue) ---")
    print(f"До удаления: {lst}")
    lst.removeByValue(30)
    print(f"removeByValue(30): {lst}")
    
    print("\n--- Разворот списка (reverse) ---")
    print(f"До разворота: {lst}")
    lst.reverse()
    print(f"После разворота: {lst}")
    
    compare_with_array()
    
    print("\n" + "=" * 60)
    print("Сравнение операций: Список vs Массив")
    print("=" * 60)
    print("""
    | Операция              | Список  | Массив  |
    |-----------------------|---------|---------|
    | Вставка в начало      | O(1)    | O(n)    |
    | Вставка в конец       | O(1)*   | O(1)**  |
    | Удаление из начала    | O(1)    | O(n)    |
    | Удаление по значению  | O(n)    | O(n)    |
    | Поиск по значению     | O(n)    | O(n)    |
    | Доступ по индексу     | O(n)    | O(1)    |
    
    * - с хранением указателя tail
    ** - амортизированно
    """)
