class StackArray:
    
    def __init__(self, initial_capacity: int = 8):
        self.data = [None] * initial_capacity
        self.capacity = initial_capacity
        self.size = 0
    
    def push(self, value):
        if self.size >= self.capacity:
            self._resize(self.capacity * 2)
        self.data[self.size] = value
        self.size += 1
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        self.size -= 1
        value = self.data[self.size]
        self.data[self.size] = None
        return value
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self.data[self.size - 1]
    
    def is_empty(self) -> bool:
        return self.size == 0
    
    def _resize(self, new_capacity: int):
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
        self.capacity = new_capacity
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        return f"StackArray({self.data[:self.size]}) <- top"


class StackLinkedList:
    
    class Node:
        def __init__(self, value):
            self.value = value
            self.next = None
    
    def __init__(self):
        self.top = None
        self.size = 0
    
    def push(self, value):
        new_node = self.Node(value)
        new_node.next = self.top
        self.top = new_node
        self.size += 1
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        value = self.top.value
        self.top = self.top.next
        self.size -= 1
        return value
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self.top.value
    
    def is_empty(self) -> bool:
        return self.top is None
    
    def __len__(self):
        return self.size
    
    def __str__(self):
        elements = []
        current = self.top
        while current:
            elements.append(str(current.value))
            current = current.next
        return f"StackLinkedList([{', '.join(reversed(elements))}]) <- top"


def is_balanced_parentheses(expression: str) -> bool:
    stack = StackArray()
    
    matching = {')': '(', ']': '[', '}': '{'}
    opening = set('([{')
    closing = set(')]}')
    
    for char in expression:
        if char in opening:
            stack.push(char)
        elif char in closing:
            if stack.is_empty():
                return False
            if stack.peek() != matching[char]:
                return False
            stack.pop()
    
    return stack.is_empty()


def is_balanced_detailed(expression: str) -> tuple:
    stack = StackArray()
    
    matching = {')': '(', ']': '[', '}': '{'}
    opening = set('([{')
    closing = set(')]}')
    
    for i, char in enumerate(expression):
        if char in opening:
            stack.push((char, i))
        elif char in closing:
            if stack.is_empty():
                return (False, i, f"Лишняя закрывающая скобка '{char}' на позиции {i}")
            top_char, top_pos = stack.peek()
            if top_char != matching[char]:
                return (False, i, f"Несоответствие скобок: '{top_char}' на позиции {top_pos} и '{char}' на позиции {i}")
            stack.pop()
    
    if not stack.is_empty():
        char, pos = stack.pop()
        return (False, pos, f"Незакрытая скобка '{char}' на позиции {pos}")
    
    return (True, -1, "Скобочная последовательность корректна")


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 5. Стек")
    print("=" * 60)
    
    print("\n--- Стек на массиве ---")
    stack_arr = StackArray()
    print(f"Пустой стек: {stack_arr}")
    
    for i in range(1, 6):
        stack_arr.push(i * 10)
        print(f"push({i * 10}): {stack_arr}")
    
    print(f"\npeek(): {stack_arr.peek()}")
    
    while not stack_arr.is_empty():
        print(f"pop(): {stack_arr.pop()}, стек: {stack_arr}")
    
    print("\n--- Стек на связном списке ---")
    stack_ll = StackLinkedList()
    print(f"Пустой стек: {stack_ll}")
    
    for i in range(1, 6):
        stack_ll.push(i * 10)
        print(f"push({i * 10}): {stack_ll}")
    
    print(f"\npeek(): {stack_ll.peek()}")
    
    while not stack_ll.is_empty():
        print(f"pop(): {stack_ll.pop()}, стек: {stack_ll}")
    
    print("\n" + "=" * 60)
    print("Проверка скобочной последовательности")
    print("=" * 60)
    
    test_cases = [
        "()",
        "()[]{}",
        "([])",
        "([{}])",
        "{[()]}",
        "(]",
        "([)]",
        "(((",
        "())",
        "{[}",
        "((a + b) * (c - d))",
        "arr[i].func(x, y)",
        "if (a && (b || c)) { return; }",
    ]
    
    print("\nПростая проверка:")
    for expr in test_cases:
        result = is_balanced_parentheses(expr)
        status = "✓" if result else "✗"
        print(f"  {status} '{expr}'")
    
    print("\nДетальная проверка:")
    detailed_cases = ["((a + b)", "(a + b))", "([)]"]
    for expr in detailed_cases:
        valid, pos, message = is_balanced_detailed(expr)
        print(f"\n  Выражение: '{expr}'")
        print(f"  {message}")
    
    print("\n" + "=" * 60)
    print("Сравнение реализаций стека")
    print("=" * 60)
    print("""
    | Реализация      | push   | pop    | peek   | Особенности          |
    |-----------------|--------|--------|--------|----------------------|
    | На массиве      | O(1)*  | O(1)   | O(1)   | Компактное хранение  |
    | На связном сп.  | O(1)   | O(1)   | O(1)   | Нет перевыделения    |
    
    * - амортизированно
    """)
