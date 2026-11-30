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

I chose to introduce $n^2$ Boolean decision variables ($\forall u \in V_1)( \forall v \in V_2): x_{u,v} \in \{0,1\}$, where:
$ x_{u,v} = 1 \iff \pi(u) = v $ 

### Constraints

There exist two real constraints. First being ensuring that the mapping is a bijection and adjacency preservation. The bijection constraint can be split into four smaller constraints. Namely,

1. Each vertex $u \in V_1$ maps to at lest one $v \in V_2$:
    $$(\forall u \in [0, n-1]): \sum_{v=0}^{n-1} x_{u, v} \ge 1 $$
2. Each vertex $u \in V_1$ maps to at most one $v \in V_2$:
    $$(\forall u \in [0, n-1]) (\forall 0 \le v_1 < v_2 < n): x_{u, v_1} + x_{u, v_2} \le 1 $$
3. Each vertex $v \in V_2$ maps to at lest one $u \in V_1$:
    $$(\forall v \in [0, n-1]): \sum_{u=0}^{n-1} x_{u, v} \ge 1 $$
4. Each vertex $v \in V_2$ maps to at most one $u \in V_1$:
    $$ (\forall v \in [0, n-1]),(\forall 0 \leq u_1 < u_2 < n): x_{u_1, v} + x_{u_2, v} \le 1 $$

The adjacency preservation criteria can be written written as:

For every unordered pair $0 \leq u_1 < u_2 < n$ and every ordered pair $v_1 \neq v_2 \in [0, n-1]$, if $( \lbrace u_1, u_2 \rbrace \in E_1) \neq (\lbrace v_1, v_2 \rbrace \in E_2)$, then $u_1$ and $u_2$ cannot simultaneously map to $v_1$ and $v_2$, i.e. $x_{u_1, v_1} + x_{u_2, v_2} \le 1$.

---

## 2. 


