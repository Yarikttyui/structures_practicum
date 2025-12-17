class BSTNode:
    
    def __init__(self, key, value=None):
        self.key = key
        self.value = value if value is not None else key
        self.left = None
        self.right = None


class BinarySearchTree:
    
    def __init__(self):
        self.root = None
        self.size = 0
    
    def insert(self, key, value=None) -> None:
        if self.root is None:
            self.root = BSTNode(key, value)
            self.size += 1
        else:
            self._insert_recursive(self.root, key, value)
    
    def _insert_recursive(self, node: BSTNode, key, value) -> None:
        if key < node.key:
            if node.left is None:
                node.left = BSTNode(key, value)
                self.size += 1
            else:
                self._insert_recursive(node.left, key, value)
        elif key > node.key:
            if node.right is None:
                node.right = BSTNode(key, value)
                self.size += 1
            else:
                self._insert_recursive(node.right, key, value)
        else:
            node.value = value
    
    def search(self, key) -> BSTNode:
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node: BSTNode, key) -> BSTNode:
        if node is None or node.key == key:
            return node
        
        if key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
    
    def contains(self, key) -> bool:
        return self.search(key) is not None
    
    def delete(self, key) -> bool:
        if self.root is None:
            return False
        
        self.root, deleted = self._delete_recursive(self.root, key)
        if deleted:
            self.size -= 1
        return deleted
    
    def _delete_recursive(self, node: BSTNode, key) -> tuple:
        if node is None:
            return None, False
        
        if key < node.key:
            node.left, deleted = self._delete_recursive(node.left, key)
            return node, deleted
        elif key > node.key:
            node.right, deleted = self._delete_recursive(node.right, key)
            return node, deleted
        else:
            if node.left is None and node.right is None:
                return None, True
            
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            
            min_node = self._find_min(node.right)
            node.key = min_node.key
            node.value = min_node.value
            node.right, _ = self._delete_recursive(node.right, min_node.key)
            return node, True
    
    def _find_min(self, node: BSTNode) -> BSTNode:
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def _find_max(self, node: BSTNode) -> BSTNode:
        current = node
        while current.right is not None:
            current = current.right
        return current
    
    def min(self):
        if self.root is None:
            return None
        return self._find_min(self.root).key
    
    def max(self):
        if self.root is None:
            return None
        return self._find_max(self.root).key
    
    def inorder(self) -> list:
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: BSTNode, result: list) -> None:
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
    
    def preorder(self) -> list:
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node: BSTNode, result: list) -> None:
        if node is not None:
            result.append(node.key)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder(self) -> list:
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node: BSTNode, result: list) -> None:
        if node is not None:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.key)
    
    def levelorder(self) -> list:
        if self.root is None:
            return []
        
        result = []
        queue = [self.root]
        
        while queue:
            node = queue.pop(0)
            result.append(node.key)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return result
    
    def height(self) -> int:
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node: BSTNode) -> int:
        if node is None:
            return 0
        return 1 + max(self._height_recursive(node.left),
                       self._height_recursive(node.right))
    
    def is_balanced(self) -> bool:
        return self._is_balanced_recursive(self.root)[0]
    
    def _is_balanced_recursive(self, node: BSTNode) -> tuple:
        if node is None:
            return True, 0
        
        left_balanced, left_height = self._is_balanced_recursive(node.left)
        if not left_balanced:
            return False, 0
        
        right_balanced, right_height = self._is_balanced_recursive(node.right)
        if not right_balanced:
            return False, 0
        
        balanced = abs(left_height - right_height) <= 1
        height = 1 + max(left_height, right_height)
        
        return balanced, height
    
    def is_valid_bst(self) -> bool:
        return self._is_valid_bst_recursive(self.root, float('-inf'), float('inf'))
    
    def _is_valid_bst_recursive(self, node: BSTNode, min_val, max_val) -> bool:
        if node is None:
            return True
        
        if node.key <= min_val or node.key >= max_val:
            return False
        
        return (self._is_valid_bst_recursive(node.left, min_val, node.key) and
                self._is_valid_bst_recursive(node.right, node.key, max_val))
    
    def visualize(self) -> str:
        if self.root is None:
            return "(пустое дерево)"
        
        lines = []
        self._visualize_recursive(self.root, "", True, lines)
        return "\n".join(lines)
    
    def _visualize_recursive(self, node: BSTNode, prefix: str, is_last: bool, lines: list):
        if node is not None:
            lines.append(prefix + ("└── " if is_last else "├── ") + str(node.key))
            
            children = []
            if node.left:
                children.append(('L', node.left))
            if node.right:
                children.append(('R', node.right))
            
            for i, (side, child) in enumerate(children):
                is_last_child = (i == len(children) - 1)
                new_prefix = prefix + ("    " if is_last else "│   ")
                self._visualize_recursive(child, new_prefix, is_last_child, lines)


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 11. Бинарное дерево поиска (BST)")
    print("=" * 60)
    
    bst = BinarySearchTree()
    
    print("\n--- Вставка элементов ---")
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for val in values:
        bst.insert(val)
        print(f"insert({val})")
    
    print(f"\nРазмер дерева: {bst.size}")
    print(f"Высота дерева: {bst.height()}")
    
    print("\n--- Структура дерева ---")
    print(bst.visualize())
    
    print("\n--- Обходы дерева ---")
    print(f"In-order (отсортированный): {bst.inorder()}")
    print(f"Pre-order: {bst.preorder()}")
    print(f"Post-order: {bst.postorder()}")
    print(f"Level-order: {bst.levelorder()}")
    
    print("\n--- Поиск ---")
    for val in [40, 25, 100]:
        node = bst.search(val)
        print(f"search({val}): {'Найдено' if node else 'Не найдено'}")
    
    print(f"\nМинимум: {bst.min()}")
    print(f"Максимум: {bst.max()}")
    
    print("\n--- Проверка свойств ---")
    print(f"Валидное BST: {bst.is_valid_bst()}")
    print(f"Сбалансированное: {bst.is_balanced()}")
    
    print("\n--- Удаление элементов ---")
    for val in [20, 30, 50]:
        print(f"\nУдаление {val}:")
        bst.delete(val)
        print(f"In-order: {bst.inorder()}")
        print(bst.visualize())
    
    print("\n" + "=" * 60)
    print("Несбалансированное дерево")
    print("=" * 60)
    
    unbalanced = BinarySearchTree()
    for val in [1, 2, 3, 4, 5]:
        unbalanced.insert(val)
    
    print("\nВставка 1, 2, 3, 4, 5 по порядку:")
    print(unbalanced.visualize())
    print(f"Высота: {unbalanced.height()}")
    print(f"Сбалансированное: {unbalanced.is_balanced()}")
    
    print("\n" + "=" * 60)
    print("Трудоемкость операций BST")
    print("=" * 60)
    print("""
    | Операция | Сбалансированное | Вырожденное |
    |----------|------------------|-------------|
    | insert   | O(log n)         | O(n)        |
    | search   | O(log n)         | O(n)        |
    | delete   | O(log n)         | O(n)        |
    | min/max  | O(log n)         | O(n)        |
    | обходы   | O(n)             | O(n)        |
    """)
