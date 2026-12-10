"""Задача 2. Дейкстра на взвешенном графе.

Подробное объяснение, сложность и визуализация:
см. README.md
"""

import heapq
import math
from typing import Dict, Hashable, List, Tuple, Union


Vertex = Hashable
WeightedAdj = Dict[Vertex, List[Tuple[Vertex, Union[int, float]]]]


def _require_vertex(vertex: object) -> Vertex:
    if isinstance(vertex, bool) or vertex is None:
        raise TypeError(f"неподходящая вершина: {vertex!r}")
    try:
        hash(vertex)
    except TypeError:
        raise TypeError(
            f"вершина должна быть хешируемой, получено: {type(vertex).__name__}"
        )
    return vertex


def _require_weight(weight: object) -> Union[int, float]:
    if isinstance(weight, bool) or not isinstance(weight, (int, float)):
        raise TypeError(
            f"вес ребра должен быть числом, получено: {type(weight).__name__}"
        )
    if isinstance(weight, float) and not math.isfinite(weight):
        raise ValueError("вес ребра должен быть конечным неотрицательным числом")
    if weight < 0:
        raise ValueError("Дейкстра не работает с отрицательными весами")
    return weight


def _parse_edge(raw: object) -> Tuple[Vertex, Union[int, float]]:
    if isinstance(raw, (list, tuple)) and len(raw) == 2:
        return _require_vertex(raw[0]), _require_weight(raw[1])
    raise TypeError(
        "ребро должно быть парой (вершина, вес), например (1, 4)"
    )


def _require_weighted(graph: object) -> WeightedAdj:
    if not isinstance(graph, dict):
        raise TypeError(
            f"ожидался словарь смежности, получено: {type(graph).__name__}"
        )
    adj: WeightedAdj = {}
    for raw_vertex, edges in graph.items():
        vertex = _require_vertex(raw_vertex)
        if not isinstance(edges, (list, tuple)):
            raise TypeError(
                f"список рёбер должен быть list/tuple, получено: {type(edges).__name__}"
            )
        adj.setdefault(vertex, [])
        for raw_edge in edges:
            neighbor, weight = _parse_edge(raw_edge)
            adj[vertex].append((neighbor, weight))
            adj.setdefault(neighbor, [])
    return adj


def dijkstra(
    graph: Dict[Vertex, List[Tuple[Vertex, Union[int, float]]]],
    start: Vertex,
) -> Dict[Vertex, Union[int, float]]:
    """Кратчайшие расстояния от start. Недостижимые вершины — float('inf').

    Целые веса не перевожу в float: иначе большие числа теряют точность.
    """
    adj = _require_weighted(graph)
    start = _require_vertex(start)
    if start not in adj:
        raise ValueError(f"стартовая вершина {start!r} отсутствует в графе")

    inf = float("inf")
    dist: Dict[Vertex, Union[int, float]] = {v: inf for v in adj}
    dist[start] = 0
    heap: List[Tuple[Union[int, float], int, Vertex]] = [(0, 0, start)]
    stamp = 0
    done = set()

    while heap:
        d, _, u = heapq.heappop(heap)
        if u in done:
            continue
        done.add(u)
        for v, weight in adj[u]:
            nd = d + weight
            if nd < dist[v]:
                dist[v] = nd
                stamp += 1
                heapq.heappush(heap, (nd, stamp, v))
    return dist


if __name__ == "__main__":
    sample = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [],
    }
    print(dijkstra(sample, 0))
