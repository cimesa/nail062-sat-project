import sys

class Graph:
    def __init__(self, n: int, edges: set[tuple[int,int]]) -> None:
        self.n = n
        self.edges = edges
        self.m = len(self.edges)
        self.adj: list[set[int]] = []
        
        for _ in range(n):
            self.adj.append(set())
        
        for u, v in edges:
            self.adj[u].add(v)
            self.adj[v].add(u)
    
    def edge_count(self) -> int:
        return self.m

    def has_edge(self, u: int, v: int) -> bool:
        return v in self.adj[u]
    
    def degree(self, u: int) -> int:
        return len(self.adj[u])


def parse_graph(lines: list[str], index: int) -> tuple[Graph, int]:
    empty = Graph(0, set())
    
    if index >= len(lines):
        print('parse_graph Error: Index where to start reading the graph is greater or equal to the number of lines in total!')
        return empty, -1
    
    graph_param = lines[index].split()
    if len(graph_param) != 2:
        print(f'parse_graph Error: Expected TWO integers for the number of vertices and edges, instead got  {len(graph_param)} many!')  
        return empty, -1
    
    n = int(graph_param[0])
    m = int(graph_param[1])
    
    if n <= 0 or m < 0:
        print(f'parse_graph Error: Invalid graph size: n={n}, m={m}')
        return empty, -1
    
    index += 1
    
    edges: set[tuple[int,int]] = set()
    
    for _ in range(m):
        if index >= len(lines):
            print('parse_graph Error: Unexpected end of file while reading edges!')
            return empty, -1
        
        edge_instance = lines[index].split()
        if len(edge_instance) != 2:
            print(f'parse_graph Error: Expected TWO integers to define the edge, instead got {len(edge_instance)} many!')  
            return empty, -1
    
        u = int(edge_instance[0])
        v = int(edge_instance[1])
        
        if ((u < 0 or u >= n) or (v < 0 or v >= n)):
            print(f'parse_graph Error: At least one vertex out of range: u = {u}, v = {v}')
            return empty, -1

        if u == v:
            print('parse_graph Error: in simple graphs self-loops are not allowed!')
            return empty, -1
        
        edge = (min(u,v), max(u,v))
        if edge in edges:
            print(f'parse_graph Error: in simple graphs duplicate edges are not allowed; Duplicate edge ({u},{v})!')
            return empty, -1 
        
        edges.add(edge)
        index += 1
    
    return Graph(n, edges), index

def input_to_lines(filepath: str) -> list[str]:
    lines: list[str] = []
    with open(filepath, 'r') as file:
        for line in file:
            stripped_line = line.strip()
            if stripped_line != '':
                lines.append(stripped_line)
    return lines
                
lines = input_to_lines(sys.argv[1])
graph1, index = parse_graph(lines, 0)
if index == -1:
    sys.exit()

graph2, index = parse_graph(lines, index)
if index == -1:
    sys.exit()
    
if ((graph1.n != graph2.n) or (graph1.m != graph2.m)):
    print('Not Isomorphic')
    sys.exit()
    
print('Graph 1:', graph1.n, graph1.m, graph1.edges)
print('Graph 2:', graph2.n, graph2.m, graph2.edges)