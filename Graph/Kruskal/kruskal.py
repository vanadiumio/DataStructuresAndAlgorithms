class DisjointSet:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, i: int) -> int:
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, u: int, v: int) -> bool:
        root_u, root_v = self.find(u), self.find(v)
        if root_u == root_v:
            return False
        if self.rank[root_u] < self.rank[root_v]:
            self.parent[root_u] = root_v
        elif self.rank[root_u] > self.rank[root_v]:
            self.parent[root_v] = root_u
        else:
            self.parent[root_v] = root_u
            self.rank[root_u] += 1
        return True


def kruskal_mst(num_vertices: int, edges: list[tuple[int, int, int]]) -> tuple[int, list[tuple[int, int, int]]]:
    """
    edges: list of (weight, u, v)
    Returns (total_weight, mst_edges)
    """
    edges.sort(key=lambda edge: edge[0])
    dsu = DisjointSet(num_vertices)
    mst_edges = []
    total_weight = 0

    for weight, u, v in edges:
        if dsu.union(u, v):
            mst_edges.append((weight, u, v))
            total_weight += weight
            if len(mst_edges) == num_vertices - 1:
                break

    return total_weight, mst_edges


# Example: 4 vertices (0..3)
graph_edges = [
    (10, 0, 1),
    (6, 0, 2),
    (5, 0, 3),
    (15, 1, 3),
    (4, 2, 3),
]

weight, mst = kruskal_mst(4, graph_edges)
print(f"Total Weight: {weight}")  # 19
print(f"MST Edges: {mst}")        # [(4, 2, 3), (5, 0, 3), (10, 0, 1)]