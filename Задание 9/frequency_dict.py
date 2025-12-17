import time
import re
from hash_table import HashTableChaining


class FrequencyMap(HashTableChaining):
    
    def increment(self, key: str, delta: int = 1) -> int:
        current = self.get(key)
        if current is None:
            current = 0
        new_value = current + delta
        self.put(key, new_value)
        return new_value
    
    def top_n(self, n: int = 10) -> list:
        all_items = []
        for bucket in self.buckets:
            for key, value in bucket:
                all_items.append((key, value))
        
        all_items.sort(key=lambda x: x[1], reverse=True)
        return all_items[:n]
    
    def items(self):
        result = []
        for bucket in self.buckets:
            for key, value in bucket:
                result.append((key, value))
        return result


class BadHashFrequencyMap(FrequencyMap):
    
    def _hash(self, key: str) -> int:
        return 1


class SumHashFrequencyMap(FrequencyMap):
    
    def _hash(self, key: str) -> int:
        return sum(ord(c) for c in key) % self.capacity


def clean_text(text: str) -> list:
    text = re.sub(r'[^a-zA-Zа-яА-ЯёЁ\s]', '', text.lower())
    words = text.split()
    return [w for w in words if len(w) > 1]


def build_frequency_dict(words: list, hash_map_class=FrequencyMap) -> tuple:
    freq_map = hash_map_class()
    
    start_time = time.perf_counter()
    for word in words:
        freq_map.increment(word)
    elapsed_time = time.perf_counter() - start_time
    
    return freq_map, elapsed_time


SAMPLE_TEXT = """
Python is a programming language that lets you work quickly and integrate systems more effectively.
Python is powerful and fast. Python plays well with others. Python runs everywhere.
Python is friendly and easy to learn. Python is open source.

Programming in Python is fun. Python programming is popular.
Python is used for web development, data science, artificial intelligence, machine learning.
Python has a large standard library and active community.

The Python programming language is widely used in the software industry.
Python is great for beginners and experts alike.
Python code is clean and readable. Python syntax is elegant.
Many developers love Python for its simplicity.

Web development with Python is efficient. Data analysis with Python is powerful.
Machine learning with Python is accessible. Python is versatile.
Python frameworks like Django and Flask are popular.
Python libraries like NumPy and Pandas are essential for data science.

Python is the language of choice for many applications.
Python continues to grow in popularity year after year.
The Python community is welcoming and supportive.
Learning Python is a great investment in your career.
"""

SAMPLE_TEXT_RU = """
Python это язык программирования который позволяет работать быстро и эффективно.
Python мощный и быстрый. Python хорошо взаимодействует с другими языками.
Python работает везде. Python дружелюбный и легкий в изучении.

Программирование на Python это весело. Программирование на Python популярно.
Python используется для веб разработки, науки о данных, искусственного интеллекта.
Python имеет большую стандартную библиотеку и активное сообщество.

Язык программирования Python широко используется в индустрии разработки.
Python отлично подходит для начинающих и экспертов.
Код на Python чистый и читаемый. Синтаксис Python элегантный.
Многие разработчики любят Python за его простоту.

Веб разработка с Python эффективна. Анализ данных с Python мощный.
Машинное обучение с Python доступно. Python универсален.
Фреймворки Python Django и Flask популярны.
Библиотеки Python NumPy и Pandas необходимы для науки о данных.

Python это язык выбора для многих приложений.
Python продолжает расти в популярности год за годом.
Сообщество Python гостеприимное и поддерживающее.
Изучение Python это отличная инвестиция в вашу карьеру.
"""


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 9. Частотный словарь")
    print("=" * 60)
    
    print("\n--- Анализ английского текста ---")
    words_en = clean_text(SAMPLE_TEXT)
    print(f"Всего слов: {len(words_en)}")
    print(f"Уникальных слов: {len(set(words_en))}")
    
    freq_map, build_time = build_frequency_dict(words_en)
    print(f"Время построения: {build_time:.6f} сек")
    
    print("\nТоп-10 самых частых слов:")
    print("-" * 30)
    for i, (word, count) in enumerate(freq_map.top_n(10), 1):
        bar = "█" * count
        print(f"{i:2d}. {word:15s} : {count:3d} {bar}")
    
    print("\n--- Анализ русского текста ---")
    words_ru = clean_text(SAMPLE_TEXT_RU)
    print(f"Всего слов: {len(words_ru)}")
    print(f"Уникальных слов: {len(set(words_ru))}")
    
    freq_map_ru, build_time_ru = build_frequency_dict(words_ru)
    print(f"Время построения: {build_time_ru:.6f} сек")
    
    print("\nТоп-10 самых частых слов:")
    print("-" * 30)
    for i, (word, count) in enumerate(freq_map_ru.top_n(10), 1):
        bar = "█" * count
        print(f"{i:2d}. {word:15s} : {count:3d} {bar}")
    
    print("\n" + "=" * 60)
    print("Сравнение хэш-функций")
    print("=" * 60)
    
    large_words = words_en * 100
    print(f"\nТестирование на {len(large_words)} словах:")
    
    freq_good, time_good = build_frequency_dict(large_words, FrequencyMap)
    print(f"\n1. Полиномиальная хэш-функция (хорошая):")
    print(f"   Время: {time_good:.6f} сек")
    
    freq_sum, time_sum = build_frequency_dict(large_words, SumHashFrequencyMap)
    print(f"\n2. Хэш-функция суммы символов (посредственная):")
    print(f"   Время: {time_sum:.6f} сек")
    print(f"   Замедление: {time_sum / time_good:.1f}x")
    
    freq_bad, time_bad = build_frequency_dict(large_words, BadHashFrequencyMap)
    print(f"\n3. Константная хэш-функция (плохая - всегда 1):")
    print(f"   Время: {time_bad:.6f} сек")
    print(f"   Замедление: {time_bad / time_good:.1f}x")
    
    print("\n" + "=" * 60)
    print("Анализ результатов")
    print("=" * 60)
    print(f"""
    При плохой хэш-функции все элементы попадают в одну ячейку,
    и хэш-таблица превращается в связный список:
    
    | Хэш-функция      | Время     | Замедление |
    |------------------|-----------|------------|
    | Полиномиальная   | {time_good:.4f} сек |    1.0x    |
    | Сумма символов   | {time_sum:.4f} сек |   {time_sum/time_good:5.1f}x    |
    | Константа (=1)   | {time_bad:.4f} сек |   {time_bad/time_good:5.1f}x    |
    
    Вывод: Хорошая хэш-функция критически важна для производительности!
    """)
    
    def show_distribution(freq_map, name):
        print(f"\n{name}:")
        for i, bucket in enumerate(freq_map.buckets[:16]):
            bar = "█" * len(bucket)
            print(f"  [{i:2d}]: {bar} ({len(bucket)})")
        if len(freq_map.buckets) > 16:
            print(f"  ... (всего {len(freq_map.buckets)} корзин)")
    
    print("\n--- Визуализация распределения по корзинам ---")
    small_words = words_en[:50]
    
    freq1, _ = build_frequency_dict(small_words, FrequencyMap)
    show_distribution(freq1, "Полиномиальная хэш-функция")
    
    freq2, _ = build_frequency_dict(small_words, BadHashFrequencyMap)
    show_distribution(freq2, "Плохая хэш-функция (константа)")
