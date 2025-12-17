class TrieNode:
    
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0


class Trie:
    
    def __init__(self):
        self.root = TrieNode()
        self.word_count = 0
    
    def insert(self, word: str, frequency: int = 1) -> None:
        node = self.root
        
        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        if not node.is_end_of_word:
            self.word_count += 1
        
        node.is_end_of_word = True
        node.frequency = frequency
    
    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end_of_word
    
    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None
    
    def _find_node(self, prefix: str) -> TrieNode:
        node = self.root
        
        for char in prefix.lower():
            if char not in node.children:
                return None
            node = node.children[char]
        
        return node
    
    def autocomplete(self, prefix: str, limit: int = 10) -> list:
        node = self._find_node(prefix)
        if node is None:
            return []
        
        words = []
        self._collect_words(node, prefix.lower(), words)
        
        words.sort(key=lambda x: x[1], reverse=True)
        
        return words[:limit]
    
    def _collect_words(self, node: TrieNode, prefix: str, words: list) -> None:
        if node.is_end_of_word:
            words.append((prefix, node.frequency))
        
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, words)
    
    def get_all_words(self) -> list:
        words = []
        self._collect_words(self.root, "", words)
        return words
    
    def update_frequency(self, word: str, frequency: int) -> bool:
        node = self._find_node(word)
        if node is not None and node.is_end_of_word:
            node.frequency = frequency
            return True
        return False
    
    def increment_frequency(self, word: str, delta: int = 1) -> int:
        node = self._find_node(word)
        if node is not None and node.is_end_of_word:
            node.frequency += delta
            return node.frequency
        else:
            self.insert(word, delta)
            return delta
    
    def visualize(self, max_depth: int = 5) -> str:
        lines = []
        lines.append("Trie структура:")
        lines.append("(root)")
        self._visualize_node(self.root, "", lines, 0, max_depth)
        return "\n".join(lines)
    
    def _visualize_node(self, node: TrieNode, prefix: str, lines: list, 
                        depth: int, max_depth: int) -> None:
        if depth >= max_depth:
            if node.children:
                lines.append(prefix + "  └── ...")
            return
        
        children = list(node.children.items())
        for i, (char, child) in enumerate(children):
            is_last = (i == len(children) - 1)
            connector = "└── " if is_last else "├── "
            
            end_marker = " ●" if child.is_end_of_word else ""
            freq_marker = f" ({child.frequency})" if child.is_end_of_word else ""
            
            lines.append(prefix + connector + char + end_marker + freq_marker)
            
            new_prefix = prefix + ("    " if is_last else "│   ")
            self._visualize_node(child, new_prefix, lines, depth + 1, max_depth)


class AutocompleteSystem:
    
    def __init__(self):
        self.trie = Trie()
        self.search_history = {}
    
    def add_word(self, word: str, frequency: int = 1) -> None:
        self.trie.insert(word, frequency)
    
    def add_words(self, words: list, frequencies: list = None) -> None:
        if frequencies is None:
            frequencies = [1] * len(words)
        
        for word, freq in zip(words, frequencies):
            self.trie.insert(word, freq)
    
    def autocomplete(self, prefix: str, limit: int = 5) -> list:
        suggestions = self.trie.autocomplete(prefix, limit)
        return [word for word, freq in suggestions]
    
    def autocomplete_with_freq(self, prefix: str, limit: int = 5) -> list:
        return self.trie.autocomplete(prefix, limit)
    
    def record_search(self, query: str) -> None:
        self.trie.increment_frequency(query)
        self.search_history[query] = self.search_history.get(query, 0) + 1
    
    def get_popular_searches(self, limit: int = 10) -> list:
        sorted_searches = sorted(self.search_history.items(), 
                                 key=lambda x: x[1], reverse=True)
        return sorted_searches[:limit]


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 10. Trie + HashMap: автодополнение")
    print("=" * 60)
    
    trie = Trie()
    
    words_with_freq = [
        ("python", 1000),
        ("programming", 800),
        ("program", 500),
        ("programmer", 300),
        ("print", 200),
        ("private", 150),
        ("public", 140),
        ("package", 130),
        ("pandas", 900),
        ("parallel", 100),
        ("parameter", 250),
        ("parse", 200),
        ("parser", 180),
        ("pattern", 350),
        ("performance", 400),
        ("postgresql", 300),
        ("project", 600),
        ("promise", 150),
        ("prototype", 120),
    ]
    
    print("\n--- Добавление слов в Trie ---")
    for word, freq in words_with_freq:
        trie.insert(word, freq)
        print(f"  insert('{word}', {freq})")
    
    print(f"\nВсего слов в Trie: {trie.word_count}")
    
    print("\n--- Структура Trie ---")
    print(trie.visualize(max_depth=4))
    
    print("\n--- Поиск слов ---")
    test_words = ["python", "pyth", "program", "xyz", "par"]
    for word in test_words:
        found = trie.search(word)
        print(f"  search('{word}'): {'Найдено' if found else 'Не найдено'}")
    
    print("\n--- Проверка префиксов ---")
    prefixes = ["py", "pro", "xyz", "pa"]
    for prefix in prefixes:
        exists = trie.starts_with(prefix)
        print(f"  starts_with('{prefix}'): {'Да' if exists else 'Нет'}")
    
    print("\n--- Автодополнение ---")
    test_prefixes = ["p", "pr", "pro", "pa", "py"]
    for prefix in test_prefixes:
        suggestions = trie.autocomplete(prefix, 5)
        print(f"\n  autocomplete('{prefix}'):")
        for word, freq in suggestions:
            print(f"    {word} (частота: {freq})")
    
    print("\n" + "=" * 60)
    print("--- Система автодополнения ---")
    print("=" * 60)
    
    ac = AutocompleteSystem()
    
    search_queries = [
        ("python tutorial", 100),
        ("python documentation", 80),
        ("python for beginners", 70),
        ("python machine learning", 90),
        ("python web development", 60),
        ("pandas dataframe", 85),
        ("pandas tutorial", 75),
        ("programming languages", 50),
        ("programming basics", 45),
    ]
    
    print("\nДобавление поисковых запросов:")
    for query, freq in search_queries:
        ac.add_word(query, freq)
    
    print("\nАвтодополнение для 'python':")
    for suggestion in ac.autocomplete("python", 5):
        print(f"  {suggestion}")
    
    print("\nАвтодополнение для 'pand':")
    for suggestion in ac.autocomplete("pand", 5):
        print(f"  {suggestion}")
    
    print("\nСимуляция поиска:")
    searches = ["python tutorial", "python tutorial", "python machine learning", 
                "pandas dataframe", "python tutorial"]
    for query in searches:
        ac.record_search(query)
        print(f"  Пользователь искал: '{query}'")
    
    print("\nПопулярные поисковые запросы:")
    for query, count in ac.get_popular_searches(5):
        print(f"  {query}: {count} раз")
