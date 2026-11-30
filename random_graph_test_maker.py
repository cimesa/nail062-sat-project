import random
import sys

def generate_random_graph(n: int, p: float):
	edges: list[tuple[int, int]] = []
	for u in range(n):
		for v in range(u + 1, n):
			if random.random() < p:
				edges.append((u, v))
	return edges

def permute_graph(edges: list[tuple[int, int]], n: int):
	perm = list(range(n))
	random.shuffle(perm)
	permuted = [(min(perm[u], perm[v]), max(perm[u], perm[v])) for u, v in edges]
	permuted.sort()
	return permuted

def graph_print(n: int, edges: list[tuple[int, int]]):
	print(f'{n} {len(edges)}')
	for u, v in edges:
		print(f'{u} {v}')

if len(sys.argv) != 3:
	print("Error arguments, use as: python random_graph_test_maker.py <n> <p>")
	sys.exit()	
else:
	n = int(sys.argv[1])
	p = float(sys.argv[2])	

	if n <= 0 or (not (0 <= p <= 1)):
		print("Error arguments, n must be positive and p must be in [0,1]")
		sys.exit()
	else:
		graph_edges_1 = generate_random_graph(n, p)
		graph_edges_2 = permute_graph(graph_edges_1, n)

		graph_print(n, graph_edges_1)
		print()
		graph_print(n, graph_edges_2)	