class TrieNode:
    
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.word = None
        self.count = 0
        self.frequency = 0


class TrieAdvanced:
    
    def __init__(self):
        self.root = TrieNode()
        self.word_count = 0
    
    def insert(self, word: str, frequency: int = 1) -> None:
        node = self.root
        word_lower = word.lower()
        
        for char in word_lower:
            if char not in node.children:
                node.children[char] = TrieNode()
            node.children[char].count += 1
            node = node.children[char]
        
        if not node.is_end_of_word:
            self.word_count += 1
        
        node.is_end_of_word = True
        node.word = word
        node.frequency = frequency
    
    def search(self, word: str) -> bool:
        node = self._find_node(word.lower())
        return node is not None and node.is_end_of_word
    
    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix.lower()) is not None
    
    def _find_node(self, prefix: str) -> TrieNode:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
    
    def count_words_with_prefix(self, prefix: str) -> int:
        node = self._find_node(prefix.lower())
        if node is None:
            return 0
        
        return self._count_words_in_subtree(node)
    
    def _count_words_in_subtree(self, node: TrieNode) -> int:
        count = 1 if node.is_end_of_word else 0
        for child in node.children.values():
            count += self._count_words_in_subtree(child)
        return count
    
    def delete(self, word: str) -> bool:
        word_lower = word.lower()
        
        if not self.search(word):
            return False
        
        self._delete_recursive(self.root, word_lower, 0)
        self.word_count -= 1
        return True
    
    def _delete_recursive(self, node: TrieNode, word: str, index: int) -> bool:
        if index == len(word):
            node.is_end_of_word = False
            node.word = None
            return len(node.children) == 0
        
        char = word[index]
        child = node.children[char]
        child.count -= 1
        
        should_delete_child = self._delete_recursive(child, word, index + 1)
        
        if should_delete_child:
            del node.children[char]
            return not node.is_end_of_word and len(node.children) == 0
        
        return False
    
    def get_all_words(self) -> list:
        words = []
        self._collect_words(self.root, words)
        return words
    
    def _collect_words(self, node: TrieNode, words: list) -> None:
        if node.is_end_of_word and node.word:
            words.append((node.word, node.frequency))
        
        for child in node.children.values():
            self._collect_words(child, words)
    
    def get_words_with_prefix(self, prefix: str) -> list:
        node = self._find_node(prefix.lower())
        if node is None:
            return []
        
        words = []
        self._collect_words(node, words)
        return words
    
    def autocomplete(self, prefix: str, limit: int = 10) -> list:
        words = self.get_words_with_prefix(prefix)
        words.sort(key=lambda x: x[1], reverse=True)
        return words[:limit]
    
    def get_longest_word(self) -> str:
        words = self.get_all_words()
        if not words:
            return None
        return max(words, key=lambda x: len(x[0]))[0]
    
    def get_shortest_word(self) -> str:
        words = self.get_all_words()
        if not words:
            return None
        return min(words, key=lambda x: len(x[0]))[0]
    
    def visualize(self, max_depth: int = 6) -> str:
        lines = []
        lines.append(f"Trie (слов: {self.word_count})")
        lines.append("(root)")
        self._visualize_node(self.root, "", lines, 0, max_depth)
        return "\n".join(lines)
    
    def _visualize_node(self, node: TrieNode, prefix: str, lines: list,
                        depth: int, max_depth: int) -> None:
        if depth >= max_depth:
            if node.children:
                lines.append(prefix + "  └── ...")
            return
        
        children = sorted(node.children.items())
        for i, (char, child) in enumerate(children):
            is_last = (i == len(children) - 1)
            connector = "└── " if is_last else "├── "
            
            markers = []
            if child.is_end_of_word:
                markers.append(f"●'{child.word}'")
            if child.count > 0:
                markers.append(f"({child.count})")
            
            marker_str = " " + " ".join(markers) if markers else ""
            lines.append(prefix + connector + char + marker_str)
            
            new_prefix = prefix + ("    " if is_last else "│   ")
            self._visualize_node(child, new_prefix, lines, depth + 1, max_depth)
    
    def __len__(self):
        return self.word_count


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 12. Trie (углубление)")
    print("=" * 60)
    
    trie = TrieAdvanced()
    
    words = ["apple", "application", "apply", "app", "banana", "band", "bandana"]
    
    print("\n--- Добавление слов с хранением целиком ---")
    for word in words:
        trie.insert(word)
        print(f"  insert('{word}')")
    
    print(f"\nВсего слов: {len(trie)}")
    
    print("\n--- Структура Trie ---")
    print(trie.visualize())
    
    print("\n--- Подсчет вариантов по префиксу ---")
    prefixes = ["app", "ban", "a", "xyz"]
    for prefix in prefixes:
        count = trie.count_words_with_prefix(prefix)
        print(f"  count_words_with_prefix('{prefix}'): {count}")
    
    print("\n--- Получение слов с префиксом ---")
    for prefix in ["app", "ban"]:
        words_list = trie.get_words_with_prefix(prefix)
        print(f"  get_words_with_prefix('{prefix}'): {[w for w, f in words_list]}")
    
    print("\n--- Удаление слов ---")
    print(f"До удаления: {[w for w, f in trie.get_all_words()]}")
    
    trie.delete("app")
    print(f"После delete('app'): {[w for w, f in trie.get_all_words()]}")
    
    trie.delete("apple")
    print(f"После delete('apple'): {[w for w, f in trie.get_all_words()]}")
    
    print(f"\nВсего слов после удаления: {len(trie)}")
    
    print("\n--- Структура после удаления ---")
    print(trie.visualize())
    
    print("\n--- Статистика ---")
    print(f"Самое длинное слово: {trie.get_longest_word()}")
    print(f"Самое короткое слово: {trie.get_shortest_word()}")
    
    print("\n" + "=" * 60)
    print("Практическое применение: словарь с частотами")
    print("=" * 60)
    
    dictionary = TrieAdvanced()
    
    words_with_freq = [
        ("the", 1000),
        ("there", 200),
        ("their", 150),
        ("them", 180),
        ("then", 250),
        ("this", 500),
        ("that", 400),
        ("these", 100),
        ("those", 80),
    ]
    
    for word, freq in words_with_freq:
        dictionary.insert(word, freq)
    
    print("\nАвтодополнение для 'th' (топ-5 по частоте):")
    for word, freq in dictionary.autocomplete("th", 5):
        print(f"  {word}: {freq}")
    
    print("\nАвтодополнение для 'the' (топ-5 по частоте):")
    for word, freq in dictionary.autocomplete("the", 5):
        print(f"  {word}: {freq}")
