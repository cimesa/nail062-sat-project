import sys
import subprocess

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

class Isomorphism:
    def __init__(self, graph1: Graph, graph2: Graph, mapping: list[int]) -> None:
        self.g1 = graph1
        self.g2 = graph2
        self.n = self.g1.n
        self.mapping = mapping
        
    def __repr__(self) -> str:
        result = ''
        for u in range(self.n):
            v = self.mapping[u]
            if u > 0:
                result += '\n'
            result += f'{u} -> {v}'
        return result
class IsomorphismEncoder:
    def __init__(self, graph1: Graph, graph2: Graph) -> None:
        self.g1 = graph1
        self.g2 = graph2
        self.n = graph1.n
    
    # +1 as 0 for glucose
    def literal_id_encoder(self, u: int,  v: int) -> int:
        pair_value = u * self.n + v
        return pair_value + 1
    
    def literal_id_decoder(self, literal_id: int) -> tuple[int, int]:
        pair_value = literal_id - 1
        u = pair_value // self.n
        v = pair_value % self.n
        return u, v
    
    #inner list represents a clause of literal (whose ids are obtained via above mapping)
    #outer list is a CNF formula
    
    def encode(self) -> list[list[int]]:
        clauses: list[list[int]] = []
        
        for u in range(self.n):
            
            # u, from Graph 1, maps to at least one v, in Graph 2.
            # Consequently, we can make a clause consisting of (u,v) forall v in Graph 2. This clause has to be true in CNF form, 
            # forcing at least one of the pair literals to be true 
             
            clause: list[int] = []
            for v in range(self.n):
                literal = self.literal_id_encoder(u, v)
                clause.append(literal)
            clauses.append(clause)    
            
            # u, from Graph 1, cannot be mapped at the same time both to v1 and v2, where v1, v2 in Graph 2. 
            # Consequently, for every distinct pairs of v1 != v2, we can make a clause that not (u,v1) or not (u,v2). 
            # Only case when this is false is when u is mapped both to v1 and v2.
        
            for v1 in range(self.n):
                for v2 in range(v1 + 1, self.n):
                    first_negation = (-1) * self.literal_id_encoder(u, v1)
                    second_negation = (-1) * self.literal_id_encoder(u, v2)
                    clause = [first_negation, second_negation]
                    clauses.append(clause)
                    
        # we do symmetrically for each v:
        
        for v in range(self.n):
             
            clause: list[int] = []
            for u in range(self.n):
                literal = self.literal_id_encoder(u, v)
                clause.append(literal)
            clauses.append(clause)    
        
            for u1 in range(self.n):
                for u2 in range(u1 + 1, self.n):
                    first_negation = (-1) * self.literal_id_encoder(u1, v)
                    second_negation = (-1) * self.literal_id_encoder(u2, v)
                    clause = [first_negation, second_negation]
                    clauses.append(clause)
                    
        # At this point we have enconded that each vertex in Graph 1 is mapped to at least one vertex in Graph 2 and at most one vertex in Graph 2,
        # and the same for all vertices in Graph 2
        # But this vertex bijecion doesn't doesn't yet satisfy anything regarding edges in two graphs
        
        # for every distinct pair of vertices u_1 < u_2 in Graph 1, we note their state 
        # we check every pair v_1 != v_2 in Graph 2 (ordered) and compare the state of edges
        # if opposite states of (u_1, u_2,) and (v_1, v_2) then add 
        # that mapping both u_1 -> v_1 and u_2 -> v_2 would break the isomorphism an edge difference would exist
        
        for u1 in range(self.n):
            for u2 in range(u1 + 1, self.n):
                edge1_state = self.g1.has_edge(u1, u2)
                for v1 in range(self.n):
                    for v2 in range(self.n):
                        if v1 != v2:
                            edge2_state = self.g2.has_edge(v1,v2)
                            if edge1_state != edge2_state:
                                first_negation = (-1) * self.literal_id_encoder(u1, v1)
                                second_negation = (-1) * self.literal_id_encoder(u2, v2)
                                clause = [first_negation, second_negation]
                                clauses.append(clause)
        
        return clauses
                   
    def decode(self, model: list[int]) -> Isomorphism:
        mapping: list[int] = [-1] * self.n
        for literal in model:
            if literal > 0: 
                u, v = self.literal_id_decoder(literal)
                mapping[u] = v
        return Isomorphism(self.g1, self.g2, mapping)
                   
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

def dimacs_cnf_from_cnf(n: int, clauses: list[list[int]]) -> str:
    dimacs = f'p cnf {n*n} {len(clauses)}\n'
    for clause in clauses:
        for literal in clause:
            dimacs += f'{literal} '
        dimacs += '0\n'
    return dimacs

def run_glucose(solver_path: str, dimacs_cnf_str: str) -> tuple[str, list[int]]:
    result = subprocess.run([solver_path, '-model'], input=dimacs_cnf_str, capture_output=True, text=True)
    status = ''
    model: list[int] = []
    
    for line in result.stdout.split('\n'):
        stripped_line = line.strip()
        if len(stripped_line) >= 2 and stripped_line[0] == 's' and stripped_line[1] == ' ':
            status = stripped_line[2:]
        elif len(stripped_line) >= 2 and stripped_line[0] == 'v' and stripped_line[1] == ' ':
            string_model = stripped_line[2:].split()
            for encoding in string_model:
                value = int(encoding)
                if value != 0:
                    model.append(value)
    
    return status, model
           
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

isomorphism_encoder = IsomorphismEncoder(graph1, graph2)
clauses = isomorphism_encoder.encode()

dimacs_cnf_string = dimacs_cnf_from_cnf(graph1.n, clauses)

status, model = run_glucose('./glucose.exe', dimacs_cnf_string)

if status == 'SATISFIABLE':
    isomorphism = isomorphism_encoder.decode(model)
    print('Isomorphic')
    print(isomorphism)
else:
    print('Not Isomorphic')