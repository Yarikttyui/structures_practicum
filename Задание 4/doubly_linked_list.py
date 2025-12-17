class DoublyNode:
    
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    
    def __init__(self):
        self.head = DoublyNode(None)
        self.tail = DoublyNode(None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    
    def insertFront(self, value) -> DoublyNode:
        return self.insertAfter(self.head, value)
    
    def insertBack(self, value) -> DoublyNode:
        return self.insertBefore(self.tail, value)
    
    def insertAfter(self, node: DoublyNode, value) -> DoublyNode:
        new_node = DoublyNode(value)
        
        new_node.prev = node
        new_node.next = node.next
        
        node.next.prev = new_node
        node.next = new_node
        
        self.size += 1
        return new_node
    
    def insertBefore(self, node: DoublyNode, value) -> DoublyNode:
        return self.insertAfter(node.prev, value)
    
    def removeNode(self, node: DoublyNode):
        if node == self.head or node == self.tail:
            raise ValueError("Cannot remove sentinel nodes")
        
        node.prev.next = node.next
        node.next.prev = node.prev
        
        node.prev = None
        node.next = None
        
        self.size -= 1
        return node.value
    
    def find(self, value) -> DoublyNode:
        current = self.head.next
        while current != self.tail:
            if current.value == value:
                return current
            current = current.next
        return None
    
    def removeByValue(self, value) -> bool:
        node = self.find(value)
        if node:
            self.removeNode(node)
            return True
        return False
    
    def getFirst(self) -> DoublyNode:
        if self.size == 0:
            return None
        return self.head.next
    
    def getLast(self) -> DoublyNode:
        if self.size == 0:
            return None
        return self.tail.prev
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        elements = []
        current = self.head.next
        while current != self.tail:
            elements.append(str(current.value))
            current = current.next
        return "DoublyLinkedList([" + " <-> ".join(elements) + "])"
    
    def to_list(self) -> list:
        result = []
        current = self.head.next
        while current != self.tail:
            result.append(current.value)
            current = current.next
        return result
    
    def to_list_reverse(self) -> list:
        result = []
        current = self.tail.prev
        while current != self.head:
            result.append(current.value)
            current = current.prev
        return result
    
    def __iter__(self):
        return DoublyLinkedListIterator(self)
    
    def reverse_iter(self):
        return DoublyLinkedListReverseIterator(self)


class DoublyLinkedListIterator:
    
    def __init__(self, dll: DoublyLinkedList):
        self.current = dll.head.next
        self.tail = dll.tail
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current == self.tail:
            raise StopIteration
        value = self.current.value
        self.current = self.current.next
        return value


class DoublyLinkedListReverseIterator:
    
    def __init__(self, dll: DoublyLinkedList):
        self.current = dll.tail.prev
        self.head = dll.head
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current == self.head:
            raise StopIteration
        value = self.current.value
        self.current = self.current.prev
        return value


class DoublyLinkedListNodeIterator:
    
    def __init__(self, dll: DoublyLinkedList, reverse: bool = False):
        self.dll = dll
        self.reverse = reverse
        if reverse:
            self.current = dll.tail.prev
        else:
            self.current = dll.head.next
    
    def __iter__(self):
        return self
    
    def __next__(self) -> DoublyNode:
        if self.reverse:
            if self.current == self.dll.head:
                raise StopIteration
            node = self.current
            self.current = self.current.prev
        else:
            if self.current == self.dll.tail:
                raise StopIteration
            node = self.current
            self.current = self.current.next
        return node


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 4. Двусвязный список")
    print("=" * 60)
    
    dll = DoublyLinkedList()
    
    print("\n--- Вставка в конец (insertBack) - O(1) ---")
    nodes = []
    for i in range(1, 6):
        node = dll.insertBack(i * 10)
        nodes.append(node)
        print(f"insertBack({i * 10}): {dll}")
    
    print("\n--- Вставка в начало (insertFront) - O(1) ---")
    dll.insertFront(5)
    print(f"insertFront(5): {dll}")
    
    print("\n--- Вставка после узла (insertAfter) - O(1) ---")
    new_node = dll.insertAfter(nodes[1], 25)
    print(f"insertAfter(узел с 20, 25): {dll}")
    
    print("\n--- Вставка перед узлом (insertBefore) - O(1) ---")
    dll.insertBefore(nodes[3], 35)
    print(f"insertBefore(узел с 40, 35): {dll}")
    
    print("\n--- Удаление узла по ссылке (removeNode) - O(1) ---")
    print(f"До удаления: {dll}")
    removed = dll.removeNode(new_node)
    print(f"removeNode(узел с 25): удалено {removed}")
    print(f"После удаления: {dll}")
    
    print("\n--- Удаление по значению (removeByValue) - O(n) ---")
    dll.removeByValue(35)
    print(f"removeByValue(35): {dll}")
    
    print("\n--- Итератор (прямой обход) ---")
    print("for value in dll:", end=" ")
    for value in dll:
        print(value, end=" ")
    print()
    
    print("\n--- Итератор (обратный обход) ---")
    print("for value in dll.reverse_iter():", end=" ")
    for value in dll.reverse_iter():
        print(value, end=" ")
    print()
    
    print("\n--- Итератор по узлам (для модификации) ---")
    print("Удаление всех узлов со значением > 30:")
    node_iter = DoublyLinkedListNodeIterator(dll)
    for node in node_iter:
        if node.value > 30:
            dll.removeNode(node)
            print(f"  Удален узел: {node.value}")
    print(f"Результат: {dll}")
    
    print("\n--- Использование с функциями Python ---")
    dll2 = DoublyLinkedList()
    for i in range(1, 11):
        dll2.insertBack(i)
    print(f"Список: {dll2}")
    print(f"list(dll2): {list(dll2)}")
    print(f"sum(dll2): {sum(dll2)}")
    print(f"max(dll2): {max(dll2)}")
    print(f"Четные числа: {[x for x in dll2 if x % 2 == 0]}")
    
    print("\n" + "=" * 60)
    print("Сравнение: Односвязный vs Двусвязный список")
    print("=" * 60)
    print("""
    | Операция                    | Односвязный | Двусвязный |
    |-----------------------------|-------------|------------|
    | Вставка в начало            | O(1)        | O(1)       |
    | Вставка в конец             | O(1)*       | O(1)       |
    | Вставка после узла          | O(1)        | O(1)       |
    | Вставка перед узлом         | O(n)**      | O(1)       |
    | Удаление узла по ссылке     | O(n)**      | O(1)       |
    | Удаление из начала          | O(1)        | O(1)       |
    | Удаление из конца           | O(n)**      | O(1)       |
    | Обход в обратном направлении| O(n²)***    | O(n)       |
    | Память на узел              | 1 указатель | 2 указателя|
    
    * - с хранением указателя на tail
    ** - нужно искать предыдущий узел
    *** - нужно каждый раз идти сначала
    """)
