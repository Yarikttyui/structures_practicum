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


def tokenize(expression: str) -> list:
    tokens = []
    i = 0
    
    while i < len(expression):
        char = expression[i]
        
        if char.isspace():
            i += 1
            continue
        
        if char.isdigit() or (char == '.' and i + 1 < len(expression) and expression[i + 1].isdigit()):
            j = i
            while j < len(expression) and (expression[j].isdigit() or expression[j] == '.'):
                j += 1
            tokens.append(float(expression[i:j]) if '.' in expression[i:j] else int(expression[i:j]))
            i = j
            continue
        
        if char == '-':
            if not tokens or (isinstance(tokens[-1], str) and tokens[-1] in '(+-*/^'):
                j = i + 1
                while j < len(expression) and expression[j].isspace():
                    j += 1
                if j < len(expression) and (expression[j].isdigit() or expression[j] == '.'):
                    k = j
                    while k < len(expression) and (expression[k].isdigit() or expression[k] == '.'):
                        k += 1
                    num = expression[j:k]
                    tokens.append(-float(num) if '.' in num else -int(num))
                    i = k
                    continue
        
        if char in '+-*/^()':
            tokens.append(char)
            i += 1
            continue
        
        raise ValueError(f"Неизвестный символ: '{char}' на позиции {i}")
    
    return tokens


def get_precedence(op: str) -> int:
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3,
    }
    return precedence.get(op, 0)


def is_left_associative(op: str) -> bool:
    return op != '^'


def infix_to_rpn(tokens: list) -> list:
    output = []
    operator_stack = StackArray()
    
    for token in tokens:
        if isinstance(token, (int, float)):
            output.append(token)
        
        elif token == '(':
            operator_stack.push(token)
        
        elif token == ')':
            while not operator_stack.is_empty() and operator_stack.peek() != '(':
                output.append(operator_stack.pop())
            if operator_stack.is_empty():
                raise ValueError("Несбалансированные скобки")
            operator_stack.pop()
        
        elif token in '+-*/^':
            while (not operator_stack.is_empty() and 
                   operator_stack.peek() != '(' and
                   (get_precedence(operator_stack.peek()) > get_precedence(token) or
                    (get_precedence(operator_stack.peek()) == get_precedence(token) and 
                     is_left_associative(token)))):
                output.append(operator_stack.pop())
            operator_stack.push(token)
        
        else:
            raise ValueError(f"Неизвестный токен: {token}")
    
    while not operator_stack.is_empty():
        op = operator_stack.pop()
        if op == '(':
            raise ValueError("Несбалансированные скобки")
        output.append(op)
    
    return output


def evaluate_rpn(tokens: list) -> float:
    stack = StackArray()
    
    for token in tokens:
        if isinstance(token, (int, float)):
            stack.push(token)
        elif token in '+-*/^':
            if len(stack) < 2:
                raise ValueError("Недостаточно операндов")
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                if b == 0:
                    raise ValueError("Деление на ноль")
                result = a / b
            elif token == '^':
                result = a ** b
            
            stack.push(result)
        else:
            raise ValueError(f"Неизвестный токен: {token}")
    
    if len(stack) != 1:
        raise ValueError("Некорректное выражение")
    
    return stack.pop()


def calculate(expression: str) -> float:
    tokens = tokenize(expression)
    rpn = infix_to_rpn(tokens)
    return evaluate_rpn(rpn)


def calculate_with_steps(expression: str) -> tuple:
    tokens = tokenize(expression)
    rpn = infix_to_rpn(tokens)
    result = evaluate_rpn(rpn)
    return result, tokens, rpn


def visualize_rpn_evaluation(tokens: list):
    stack = []
    print("\nПошаговое вычисление ОПН:")
    print("-" * 50)
    
    for token in tokens:
        if isinstance(token, (int, float)):
            stack.append(token)
            print(f"Число {token}: стек = {stack}")
        else:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            elif token == '^':
                result = a ** b
            stack.append(result)
            print(f"Операция {a} {token} {b} = {result}: стек = {stack}")
    
    print("-" * 50)
    print(f"Результат: {stack[0]}")
    return stack[0]


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 7. Калькулятор")
    print("=" * 60)
    
    print("\n--- Примеры вычислений ---")
    
    expressions = [
        "2 + 3",
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "10 / 2 - 3",
        "2 ^ 3",
        "2 ^ 3 ^ 2",
        "3 + 4 * 2 / (1 - 5) ^ 2",
        "((15 / (7 - (1 + 1))) * 3) - (2 + (1 + 1))",
    ]
    
    for expr in expressions:
        result, tokens, rpn = calculate_with_steps(expr)
        print(f"\nВыражение: {expr}")
        print(f"Токены: {tokens}")
        print(f"ОПН: {rpn}")
        print(f"Результат: {result}")
    
    print("\n" + "=" * 60)
    print("Детальное вычисление выражения")
    print("=" * 60)
    
    expr = "3 + 4 * 2 / (1 - 5) ^ 2"
    print(f"\nВыражение: {expr}")
    
    tokens = tokenize(expr)
    print(f"Токены: {tokens}")
    
    rpn = infix_to_rpn(tokens)
    print(f"ОПН (Обратная польская нотация): {rpn}")
    
    visualize_rpn_evaluation(rpn)
    
    print("\n" + "=" * 60)
    print("Интерактивный режим")
    print("=" * 60)
    print("Введите выражение (или 'q' для выхода):")
    
    while True:
        try:
            expr = input("\n> ")
            if expr.lower() == 'q':
                break
            if not expr.strip():
                continue
            
            result = calculate(expr)
            print(f"= {result}")
        except ValueError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Ошибка: {e}")
