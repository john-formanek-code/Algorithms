from typing import List, Tuple, Dict, Optional
import heapq
import math
from collections import deque

Adj = List[List[Tuple[int, float]]]

def dijkstra(
    graph: Adj,
    source: int,
    target: Optional[int] = None,
    check_negative: bool = True,
) -> Tuple[List[float], List[Optional[int]]]:
    n = len(graph)
    if check_negative:
        for u in range(n):
            for v, w in graph[u]:
                if w < 0:
                    raise ValueError("Dijkstra vyžaduje nezáporné váhy")
    dist = [math.inf] * n
    parent: List[Optional[int]] = [None] * n
    dist[source] = 0.0
    pq: List[Tuple[float, int]] = [(0.0, source)]

    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:
            continue  # stale
        if target is not None and u == target:
            break
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, parent

def reconstruct_path(parent: List[Optional[int]], s: int, t: int) -> List[int]:
    path = []
    cur = t
    while cur is not None:
        path.append(cur)
        if cur == s: break
        cur = parent[cur]
    if not path or path[-1] != s:
        return []  # nedosažitelné
    return path[::-1]

def dijkstra_multisource(graph: Adj, sources: List[int]) -> Tuple[List[float], List[Optional[int]]]:
    n = len(graph)
    dist = [math.inf] * n
    parent: List[Optional[int]] = [None] * n
    pq: List[Tuple[float, int]] = []
    for s in sources:
        dist[s] = 0.0
        heapq.heappush(pq, (0.0, s))
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]: continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, parent

def bfs01(graph: List[List[Tuple[int, int]]], s: int) -> Tuple[List[int], List[Optional[int]]]:
    """0-1 BFS: w ∈ {0,1} ⇒ O(m)"""
    n = len(graph)
    dist = [10**18] * n
    parent: List[Optional[int]] = [None] * n
    dist[s] = 0
    dq = deque([s])
    while dq:
        u = dq.popleft()
        for v, w in graph[u]:
            nd = dist[u] + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)
    return dist, parent
