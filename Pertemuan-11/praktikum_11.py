from custom_queue import LinkedQueue
class GraphMatrix:
    """Representasi Graf menggunakan Adjacency Matrix (Array 2D)."""
    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed
        # Inisialisasi matriks V x V bernilai 0
        self.matrix = [[0 for _ in range(num_vertices)] for _ in
range(num_vertices)]

    def add_edge(self, u, v, weight=1):
        """Menambahkan sisi antara simpul u dan v."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        self.matrix[u][v] = weight
        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Menghapus sisi antara simpul u dan v."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        self.matrix[u][v] = 0
        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        """Memeriksa koneksi langsung u ke v dalam waktu O(1)."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self.matrix[u][v] != 0

    def _validate_vertex(self, v):
        if not 0 <= v < self.num_vertices:
            raise IndexError(f"Indeks simpul {v} di luar jangkauan (0..{self.num_vertices - 1})!")

    def display(self):
        """Menampilkan isi Adjacency Matrix ke terminal."""
        for row in self.matrix:
            print(" ".join(f"{val:2d}" for val in row))

class GraphList:
    """Representasi Graf menggunakan Adjacency List (Hemat Memori O(V + E))."""
    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """Menambahkan simpul baru ke dalam graf."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u, v):
        """Menambahkan sisi dari simpul u ke v."""
        self.add_vertex(u)
        self.add_vertex(v)
        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)
        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    def bfs(self, start_vertex):
        """Breadth-First Search menggunakan LinkedQueue kustom."""
        if start_vertex not in self.adj_list:
            raise ValueError(f"Simpul awal '{start_vertex}' tidak ditemukan!")
        visited = set()
        queue = LinkedQueue()
        result = []
        visited.add(start_vertex)
        queue.enqueue(start_vertex)
        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current)
            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)
        return result

    def dfs(self, start_vertex):
        """Depth-First Search menggunakan rekursi dan visited set."""
        if start_vertex not in self.adj_list:
            raise ValueError(f"Simpul awal '{start_vertex}' tidak ditemukan!")
        visited = set()
        result = []
        self._dfs_recursive(start_vertex, visited, result)
        return result
    
    def _dfs_recursive(self, current, visited, result):
        visited.add(current)
        result.append(current)
        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)
    def has_cycle_undirected(self):
            """Mendeteksi apakah terdapat siklus pada Undirected Graph menggunakan DFS."""
            visited = set()
            def _dfs_cycle(current, parent):
                visited.add(current)
                for neighbor in self.adj_list[current]:
                    if neighbor not in visited:
                        if _dfs_cycle(neighbor, current):
                            return True
                    elif neighbor != parent:
                        # Ditemukan tetangga yang sudah dikunjungi dan bukan parent langsung!
                        return True
                return False
            for vertex in self.adj_list:
                if vertex not in visited:
                    if _dfs_cycle(vertex, None):
                        return True
            return False

    def shortest_path_bfs(self, start, goal):
        """Mencari jalur dengan jumlah langkah (hop) terpendek menggunakan BFS."""
        if start not in self.adj_list or goal not in self.adj_list:
            return None 
        visited = set()
        queue = LinkedQueue()
        queue.enqueue([start]) 
        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]
            if current == goal:
                return path
            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.enqueue(new_path)

        return None  # Tidak ada jalur yang menghubungkan start dan goal
        

# Tugas 1
if __name__ == "__main__":
    print("=== GRAPH MATRIX ===")
    gn = GraphMatrix(5, directed=False)

    edges = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4)]
    for u, v in edges:
        gn.add_edge(u, v)
    gn.display()

# Tugas 2
    print("=== GRAPH LIST ===")
    gl = GraphList(directed=False)

    edges = [("Malang", "Surabaya"), ("Malang", "Blitar"), ("Surabaya", "Gresik"), ("Surabaya", "Mojokerto"), ("Blitar", "Kediri"), ("Mojokerto", "Kediri")]
    for u, v in edges:
        gl.add_edge(u, v)

    print("BFS:", gl.bfs("Malang"))
    print("DFS:", gl.dfs("Malang"))

# Tugas 3
    print("=== DETEKSI SIKLUS ===")
    print("Apakah terdapat siklus pada graf undirected?", gl.has_cycle_undirected())
    print("=== SHORTEST PATH BFS ===")
    print("Jalur terpendek dari Malang ke Kediri:", gl.shortest_path_bfs("Malang", "Kediri"))
