from math import isclose
from DijkstruvAlg import dijkstra, reconstruct_path, bfs01

def test_line_graph():
    # 0 --1--> 1 --1--> 2 --1--> 3
    g = [[(1,1.0)], [(2,1.0)], [(3,1.0)], []]
    dist, par = dijkstra(g, 0)
    assert isclose(dist[3], 3.0)
    assert reconstruct_path(par, 0, 3) == [0,1,2,3]

def test_unreachable():
    g = [[], []]
    dist, par = dijkstra(g, 0)
    assert dist[1] == float("inf")
    assert reconstruct_path(par, 0, 1) == []

def test_01_bfs():
    # 0 --0--> 1 --1--> 2; 0 --1--> 2  (nejkratší 0->1->2 s nákladem 1)
    g = [[(1,0),(2,1)], [(2,1)], []]
    dist, par = bfs01(g, 0)
    assert dist[2] == 1
