import random, timeit
from DijkstruvAlg import dijkstra

def gen_graph(n, m):
    g = [[] for _ in range(n)]
    for _ in range(m):
        u = random.randrange(n)
        v = random.randrange(n)
        w = random.random()  # >= 0
        g[u].append((v, w))
    return g

g = gen_graph(10000, 70000)
print(timeit.timeit(lambda: dijkstra(g, 0), number=1))
