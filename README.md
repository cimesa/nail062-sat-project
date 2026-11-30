# Graph Isomorphism Sat Solver

A Python program that solves the **Graph Isomorphism** decision problem by encoding it into DIMACS CNF and solving it by **Glucose 4.2** SAT solver.

## 1. Problem Description

### Parameters

We are given simple, undirected graphs $$G_1 = (V_1 , E_1), G_2 = (V_2, E_2)$$. We further let:
* $n_1 = |V_1|$ and $n_2 = |V_2|$ are the numbers of vertices of graphs $G_1$ and $G_2$, respectively, and the vertex sets are $V_1 = [0, n_1-1]$ and $V_2 = [0, n_2-1]$
* $m_1 = |E_1|$ and $m_2 = |E_2|$ are the numbers of undirected edges of graphs $G_1$ and $G_2$, respectively. Graphs contain no self-loops and no duplicate edges.

If $n_1 \neq n_2$ or $m_1 \neq m_2$, it immediately follows that graphs cannot be isomorphic (`Not Isomorphic`). Thus, we let $n=n_1=n_2$ and $m=m_1=m_2$.

### Decision Problem

Determine whether there exists a bijection $\pi : V_1 \to V_2$ such that for all distinct vertices $u_1,u_2 \in V_1$: 

$$ \lbrace u_1, u_2 \rbrace \in E_1 \iff \lbrace \pi(u_1), \pi(u_2) \rbrace \in E_2 $$

### Decision Variables

I chose to introduce $n^2$ Boolean decision variables $(\forall u \in V_1)( \forall v \in V_2): x_{u,v} \in \lbrace 0,1 \rbrace, \text{ where } x_{u,v}=1 \iff \pi(u)=v$

### Constraints

There exist two real constraints. First being ensuring that the mapping is a bijection and adjacency preservation. The bijection constraint can be split into four smaller constraints. Namely,

1. Each vertex $u \in V_1$ maps to at lest one $v \in V_2$:
    $$(\forall u \in [0, n-1]): \sum_{v=0}^{n-1} x_{u, v} \ge 1 $$
2. Each vertex $u \in V_1$ maps to at most one $v \in V_2$:
    $$\forall u \in [0, n-1], 0 \le v_1 < v_2 < n: x_{u, v_1} + x_{u, v_2} \le 1 $$
3. Each vertex $v \in V_2$ maps to at lest one $u \in V_1$:
    $$(\forall v \in [0, n-1]): \sum_{u=0}^{n-1} x_{v, u} \ge 1 $$
4. Each vertex $v \in V_2$ maps to at most one $u \in V_1$:
    $$\forall v \in [0, n-1], 0 \le u_1 < u_2 < n: x_{v, u_1} + x_{v, u_2} \le 1 $$

The adjacency preservation criteria can be written written as:

For every unordered pair $0 \leq u_1 < u_2 < n$ and every ordered pair $v_1 \neq v_2 \in [0, n-1]$, if $( \lbrace u_1, u_2 \rbrace \in E_1) \neq (\lbrace v_1, v_2 \rbrace \in E_2)$, then $u_1$ and $u_2$ cannot simultaneously map to $v_1$ and $v_2$, i.e. $x_{u_1, v_1} + x_{u_2, v_2} \le 1$.

---

## 2. CNF Encoding

### Chosen Encoding

Each pair $(u, v)$ is mapped to a positive 1-based DIMACS variable, as 0 is reserved for the clause terminator in DIMACS, as follows:
$$ \text{id_literal}_(u, v) = u \cdot n + v + 1} $$, which belongs in [1,n^2].

Inverse decoding from a positive literal $l$to a pair $(u, v)$ is done as follows:
$$ u = (l-1) // n, v = (l-1) % n $$

The encoder (`IsomorphicEncoder`) generates the following clauses:
* Bijection constraints:
    * For each $u \in [0, n-1]$, add a clause $(x_{u, 0} \lor x_{u, 1} \lor ... \lor x_{u, n-1})$ to ensure that each vertex in $G_1$ maps to at least one vertex in $G_2$.
    * For each $u \in [0, n-1]$ and for all pairs of distinct vertices $v_1, v_2 \in [0, n-1]$, add a clause $(\lnot x_{u, v_1} \lor \lnot x_{u, v_2})$ to ensure that each vertex in $G_1$ maps to at most one vertex in $G_2$.
    * For each $v \in [0, n-1]$, add a clause $(x_{0, v} \lor x_{1, v} \lor ... \lor x_{n-1, v})$ to ensure that each vertex in $G_2$ maps to at least one vertex in $G_1$.
    * For each $v \in [0, n-1]$ and for all pairs of distinct vertices $u_1, u_2 \in [0, n-1]$, add a clause $(\lnot x_{u_1, v} \lor \lnot x_{u_2, v})$ to ensure that each vertex in $G_2$ maps to at most one vertex in $G_1$.
* Adjacency preservation constraints:
    * For each unordered pair of distinct vertices $u_1, u_2 \in [0, n-1]$ and for each ordered pair of distinct vertices $v_1, v_2 \in [0, n-1]$, if $(\lbrace u_1, u_2 \rbrace \in E_1) \neq (\lbrace v_1, v_2 \rbrace \in E_2)$, add a clause $(\lnot x_{u_1, v_1} \lor \lnot x_{u_2, v_2})$ to ensure that the adjacency is preserved.

In total, the formula uses $n^2$ variables and $O(n^4)$ clauses.

---

## 3. User Documentation

### Prerequisites

* Python 3; standard libraries: `sys` and `subprocess`
* Glucose 4.2 executable places in the project root directory:
    * Windows: `./glucose.exe` (default in graph_isomorphism.py)
    * Linux / macOS: `./glucose` (update of `solver_path` needed in graph_isomorphism.py at line 238)

### Usage

Run the script `graph_isomorphism.py`, from the root repository, with the path to an instance file:
```bash
python graph_isomorphism.py <path_to_instance_file>
```
### Input Format

The input file describes $G_1$ and $G_2$, sequentially, and should be in the following format:
```plaintext
n1 m1
u1_1 u2_1
...
u1_{m1} u2_{m1}

n2 m2
v1_1 v2_1
...
v1_{m2} v2_{m2}
```
Where:
`n1 m1` are the number of vertices and edges in $G_1$, followed by $m_1$ lines of edges, each line containing two integers representing an edge between vertices `u1_i` and `u2_i`. The same format follows for $G_2$.

### Output Format

The output will be either:
1. `Isomorphic` if the graphs are isomorphic, followed by a mapping of vertices from $V_1$ to $V_2$.
```plaintext
Isomorphic
0 -> 0
1 -> 3
2 -> 1
3 -> 2
```
2. `Not Isomorphic` if the graphs are not isomorphic.
3. `parge_graph: Error ...` if the input file is malformed.

---

## 4. Tests

All tests are located in the `tests` directory. The three primary benchmark instances are:

1. ** Small human-verifiable SAT test (`tests/test_small_human_verifiable_SAT.txt`) **
    Two isomorphic graphs with 3 vertices and 1 edge each, and a clear bijection between the vertices of two edges and arbitrary pairing(s) otherwise is visible. The expected output is `Isomorphic` with a valid mapping, which the program produces.

2. ** Small human-verifiable UNSAT test (`tests/test_small_human_verifiable_UNSAT.txt`) **
    Two non-isomorphic graphs with 4 vertices and 2 edges each, and a clear difference in terms of structure, i.e., the first graphs consists of two isolated edges, while in the second graph two edges form a path. The expected output is `Not Isomorphic`, which the program produces.

3. ** Hard SAT instance (tests/test_hard_SAT.txt) **
    Two isomorphic graphs with 55 vertices and 144 edges each, and the SAT Solver finished in roughly 15 seconds. The expected output is `Isomorphic`, as graph are permutations of each other, generated by `random_graph_test_maker.py`. The expected output is `Isomorphic`, which the program produces.

In addition to the above three tests, I have also included other auxiliary tests, to test Error production. These include: `test_duplicate_edges.txt`, `test_intermediate_test.txt`, `test_invalid_edge.txt`, `test_invalid_ints1.txt`, `test_invalid_ints2.txt`, `test_not_graph.txt`, `test_trivial_isomorphic.txt`, `test_trivial_not_isomorphic.txt`, `test_trivial_not_isomorphic2.txt`, `test_unexpected_end.txt`, `test_vertex_out_of_range.txt`. All of these tests produce the expected messages.

---

## 5. Performance

As I had no clue what graphs might perform well for the given setting, I have decided to go down the route of random graphs and compare them against their permutation (so I know that the graphs are isomorphic). For this purpose, I impelemented random_graph_test_maker.py, which generates random graphs with a given number of vertices where each edge has the probability $p$to be included, and then permutes the vertices to create an isomorphic graph.

Trying out different values I obtained that  (30,0.3) was solved almost instantly, (100,0.1) didn't terminate for the period I was waiting for, (50,0.1) was noticebable, but definitely below 10 seconds, and (55,0.1) yielded the current test_hard_SAT.txt