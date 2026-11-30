class Graph:
    def __init__(self, n: int, edges: set[tuple[int,int]]) -> None:
        self.n = n
        self.edges = edges
        self.m = len(self.edges)
        self.adj: list[set[int]] = [set() for _ in range(n)]
        for u, v in edges:
            self.adj[u].add(v)
            self.adj[v].add(u)
    
    def edge_count(self) -> int:
        return self.m

    def has_edge(self, u: int, v: int) -> bool:
        return v in self.adj[u]
    
    def degree(self, u: int) -> int:
        return len(self.ajd[u])