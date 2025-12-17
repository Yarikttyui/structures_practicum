from collections import deque


class GraphAdjacencyMatrix:
    
    def __init__(self, num_vertices: int, directed: bool = False):
        self.num_vertices = num_vertices
        self.directed = directed
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]
    
    def add_edge(self, u: int, v: int, weight: int = 1) -> None:
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight
    
    def remove_edge(self, u: int, v: int) -> None:
        self.matrix[u][v] = 0
        if not self.directed:
            self.matrix[v][u] = 0
    
    def has_edge(self, u: int, v: int) -> bool:
        return self.matrix[u][v] != 0
    
    def get_neighbors(self, v: int) -> list:
        neighbors = []
        for i in range(self.num_vertices):
            if self.matrix[v][i] != 0:
                neighbors.append(i)
        return neighbors
    
    def get_degree(self, v: int) -> int:
        return sum(1 for i in range(self.num_vertices) if self.matrix[v][i] != 0)
    
    def __str__(self):
        result = "Матрица смежности:\n"
        result += "    " + " ".join(f"{i:2d}" for i in range(self.num_vertices)) + "\n"
        for i in range(self.num_vertices):
            result += f"{i:2d}: " + " ".join(f"{x:2d}" for x in self.matrix[i]) + "\n"
        return result


class GraphAdjacencyList:
    
    def __init__(self, num_vertices: int = 0, directed: bool = False):
        self.directed = directed
        self.adj_list = {}
        for i in range(num_vertices):
            self.adj_list[i] = []
    
    def add_vertex(self, v) -> None:
        if v not in self.adj_list:
            self.adj_list[v] = []
    
    def add_edge(self, u, v, weight: int = 1) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        
        self.adj_list[u].append((v, weight))
        if not self.directed:
            self.adj_list[v].append((u, weight))
    
    def remove_edge(self, u, v) -> None:
        self.adj_list[u] = [(n, w) for n, w in self.adj_list[u] if n != v]
        if not self.directed:
            self.adj_list[v] = [(n, w) for n, w in self.adj_list[v] if n != u]
    
    def has_edge(self, u, v) -> bool:
        if u not in self.adj_list:
            return False
        return any(n == v for n, w in self.adj_list[u])
    
    def get_neighbors(self, v) -> list:
        if v not in self.adj_list:
            return []
        return [n for n, w in self.adj_list[v]]
    
    def get_vertices(self) -> list:
        return list(self.adj_list.keys())
    
    def get_degree(self, v) -> int:
        return len(self.adj_list.get(v, []))
    
    @property
    def num_vertices(self) -> int:
        return len(self.adj_list)
    
    @property
    def num_edges(self) -> int:
        count = sum(len(neighbors) for neighbors in self.adj_list.values())
        return count if self.directed else count // 2
    
    def __str__(self):
        result = "Список смежности:\n"
        for v in sorted(self.adj_list.keys()):
            neighbors = self.adj_list[v]
            neighbor_str = ", ".join(f"{n}(w={w})" for n, w in neighbors)
            result += f"  {v}: [{neighbor_str}]\n"
        return result


def bfs(graph, start) -> dict:
    visited = {start: 0}
    parent = {start: None}
    queue = deque([start])
    order = []
    
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                visited[neighbor] = visited[vertex] + 1
                parent[neighbor] = vertex
                queue.append(neighbor)
    
    return {'distances': visited, 'parent': parent, 'order': order}


def dfs(graph, start) -> dict:
    visited = set()
    parent = {start: None}
    order = []
    
    def dfs_recursive(vertex):
        visited.add(vertex)
        order.append(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                parent[neighbor] = vertex
                dfs_recursive(neighbor)
    
    dfs_recursive(start)
    return {'visited': visited, 'parent': parent, 'order': order}


def dfs_iterative(graph, start) -> dict:
    visited = set()
    parent = {start: None}
    order = []
    stack = [start]
    
    while stack:
        vertex = stack.pop()
        
        if vertex in visited:
            continue
        
        visited.add(vertex)
        order.append(vertex)
        
        for neighbor in reversed(graph.get_neighbors(vertex)):
            if neighbor not in visited:
                parent[neighbor] = vertex
                stack.append(neighbor)
    
    return {'visited': visited, 'parent': parent, 'order': order}


def shortest_path_bfs(graph, start, end) -> list:
    if start == end:
        return [start]
    
    visited = {start}
    parent = {start: None}
    queue = deque([start])
    
    while queue:
        vertex = queue.popleft()
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = vertex
                
                if neighbor == end:
                    path = []
                    current = end
                    while current is not None:
                        path.append(current)
                        current = parent[current]
                    return list(reversed(path))
                
                queue.append(neighbor)
    
    return None


def find_connected_components(graph) -> list:
    visited = set()
    components = []
    
    for vertex in graph.get_vertices():
        if vertex not in visited:
            result = bfs(graph, vertex)
            component = result['order']
            components.append(component)
            visited.update(component)
    
    return components


if __name__ == "__main__":
    print("=" * 60)
    print("Задание 13. Графы")
    print("=" * 60)
    
    print("\n--- Граф на матрице смежности ---")
    g_matrix = GraphAdjacencyMatrix(5)
    
    edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 4)]
    for u, v in edges:
        g_matrix.add_edge(u, v)
    
    print(g_matrix)
    
    print("\n--- Граф на списке смежности ---")
    g_list = GraphAdjacencyList(5)
    
    for u, v in edges:
        g_list.add_edge(u, v)
    
    print(g_list)
    
    print("\n--- BFS (обход в ширину) ---")
    bfs_result = bfs(g_list, 0)
    print(f"Порядок обхода от вершины 0: {bfs_result['order']}")
    print(f"Расстояния от 0: {bfs_result['distances']}")
    
    print("\n--- DFS (обход в глубину) ---")
    dfs_result = dfs(g_list, 0)
    print(f"Порядок обхода от вершины 0: {dfs_result['order']}")
    
    print("\n--- Итеративный DFS ---")
    dfs_iter_result = dfs_iterative(g_list, 0)
    print(f"Порядок обхода: {dfs_iter_result['order']}")
    
    print("\n--- Кратчайший путь (BFS) ---")
    for end in range(5):
        path = shortest_path_bfs(g_list, 0, end)
        print(f"Путь 0 -> {end}: {path}")
    
    print("\n" + "=" * 60)
    print("Несвязный граф")
    print("=" * 60)
    
    g_disconnected = GraphAdjacencyList()
    g_disconnected.add_edge(0, 1)
    g_disconnected.add_edge(1, 2)
    g_disconnected.add_edge(3, 4)
    g_disconnected.add_edge(5, 6)
    g_disconnected.add_edge(6, 7)
    
    print(g_disconnected)
    
    components = find_connected_components(g_disconnected)
    print(f"Компоненты связности: {components}")
    
    print("\n" + "=" * 60)
    print("Сравнение представлений графа")
    print("=" * 60)
    print("""
    | Операция          | Матрица    | Список      |
    |-------------------|------------|-------------|
    | Память            | O(V²)      | O(V + E)    |
    | Добавить ребро    | O(1)       | O(1)        |
    | Удалить ребро     | O(1)       | O(degree)   |
    | Проверить ребро   | O(1)       | O(degree)   |
    | Получить соседей  | O(V)       | O(degree)   |
    
    Матрица лучше для:
    - Плотных графов (много ребер)
    - Частой проверки наличия ребер
    
    Список лучше для:
    - Разреженных графов
    - Обходов графа (BFS, DFS)
    """)
