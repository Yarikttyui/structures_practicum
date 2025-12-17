from collections import deque
import sys

sys.setrecursionlimit(10000)


def count_islands_dfs(grid: list) -> int:
    if not grid or not grid[0]:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    islands = 0
    
    def dfs(r: int, c: int):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != 1:
            return
        
        grid[r][c] = -1
        
        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                islands += 1
                dfs(r, c)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == -1:
                grid[r][c] = 1
    
    return islands


def count_islands_bfs(grid: list) -> int:
    if not grid or not grid[0]:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    islands = 0
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def bfs(start_r: int, start_c: int):
        queue = deque([(start_r, start_c)])
        grid[start_r][start_c] = -1
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = -1
                    queue.append((nr, nc))
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                islands += 1
                bfs(r, c)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == -1:
                grid[r][c] = 1
    
    return islands


def count_islands_8_directions(grid: list) -> int:
    if not grid or not grid[0]:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    islands = 0
    
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1)
    ]
    
    def dfs(r: int, c: int):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != 1:
            return
        
        grid[r][c] = -1
        
        for dr, dc in directions:
            dfs(r + dr, c + dc)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                islands += 1
                dfs(r, c)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == -1:
                grid[r][c] = 1
    
    return islands


def find_max_island_area(grid: list) -> int:
    if not grid or not grid[0]:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    max_area = 0
    
    def dfs(r: int, c: int) -> int:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != 1:
            return 0
        
        grid[r][c] = -1
        area = 1
        
        area += dfs(r - 1, c)
        area += dfs(r + 1, c)
        area += dfs(r, c - 1)
        area += dfs(r, c + 1)
        
        return area
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                area = dfs(r, c)
                max_area = max(max_area, area)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == -1:
                grid[r][c] = 1
    
    return max_area


def visualize_grid(grid: list, title: str = ""):
    if title:
        print(title)
    
    for row in grid:
        line = ""
        for cell in row:
            if cell == 1:
                line += "██"
            else:
                line += "░░"
        print(line)
    print()


def label_islands(grid: list) -> list:
    if not grid or not grid[0]:
        return []
    
    rows = len(grid)
    cols = len(grid[0])
    labeled = [[0] * cols for _ in range(rows)]
    island_id = 0
    
    def bfs(start_r: int, start_c: int, label: int):
        queue = deque([(start_r, start_c)])
        labeled[start_r][start_c] = label
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and 
                    grid[nr][nc] == 1 and labeled[nr][nc] == 0):
                    labeled[nr][nc] = label
                    queue.append((nr, nc))
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and labeled[r][c] == 0:
                island_id += 1
                bfs(r, c, island_id)
    
    return labeled


def copy_grid(grid: list) -> list:
    return [row[:] for row in grid]


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 14. Задача 'Острова'")
    print("=" * 60)
    
    grid1 = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 1]
    ]
    
    print("\n--- Пример 1 ---")
    visualize_grid(grid1, "Карта:")
    
    count = count_islands_dfs(copy_grid(grid1))
    print(f"Количество островов (DFS): {count}")
    
    count = count_islands_bfs(copy_grid(grid1))
    print(f"Количество островов (BFS): {count}")
    
    grid2 = [
        [1, 1, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]
    
    print("\n--- Пример 2 ---")
    visualize_grid(grid2, "Карта:")
    print(f"Количество островов: {count_islands_dfs(copy_grid(grid2))}")
    
    grid3 = [
        [1, 0, 0, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 0, 0, 1]
    ]
    
    print("\n--- Пример 3 (4 направления vs 8 направлений) ---")
    visualize_grid(grid3, "Карта:")
    print(f"Островов (4 направления): {count_islands_dfs(copy_grid(grid3))}")
    print(f"Островов (8 направлений): {count_islands_8_directions(copy_grid(grid3))}")
    
    print("\n--- Максимальная площадь острова ---")
    grid4 = [
        [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
        [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]
    ]
    visualize_grid(grid4, "Карта:")
    print(f"Количество островов: {count_islands_dfs(copy_grid(grid4))}")
    print(f"Максимальная площадь: {find_max_island_area(copy_grid(grid4))}")
    
    print("\n--- Разметка островов ---")
    labeled = label_islands(copy_grid(grid1))
    print("Исходная карта -> Разметка:")
    for i, row in enumerate(grid1):
        orig = " ".join(str(x) for x in row)
        lab = " ".join(str(x) for x in labeled[i])
        print(f"  {orig}  |  {lab}")
    
    print("\n" + "=" * 60)
    print("Алгоритм")
    print("=" * 60)
    print("""
    1. Проходим по всем клеткам сетки
    2. Когда находим 1 (землю):
       - Увеличиваем счетчик островов
       - Запускаем DFS/BFS чтобы "затопить" весь остров
    3. При "затоплении" помечаем клетки как посещенные
    
    Трудоемкость: O(M × N)
    Память: O(M × N) для DFS (стек рекурсии), O(min(M, N)) для BFS
    """)
