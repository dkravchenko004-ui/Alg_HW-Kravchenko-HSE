"""Задача 1. Компоненты связности неориентированного графа.

Подробное объяснение, сложность и визуализация:
см. README.md
"""

from typing import Dict, Hashable, List, Sequence, Set


Vertex = Hashable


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


def _require_adj(graph: object) -> Dict[Vertex, List[Vertex]]:
    if not isinstance(graph, dict):
        raise TypeError(
            f"ожидался словарь смежности, получено: {type(graph).__name__}"
        )
    adj: Dict[Vertex, List[Vertex]] = {}
    for raw_vertex, neighbors in graph.items():
        vertex = _require_vertex(raw_vertex)
        if not isinstance(neighbors, (list, tuple)):
            raise TypeError(
                f"список соседей должен быть list/tuple, получено: {type(neighbors).__name__}"
            )
        adj.setdefault(vertex, [])
        for raw_neighbor in neighbors:
            neighbor = _require_vertex(raw_neighbor)
            adj[vertex].append(neighbor)
            adj.setdefault(neighbor, [])
    return adj


def _undirected(adj: Dict[Vertex, List[Vertex]]) -> Dict[Vertex, Set[Vertex]]:
    """Ребро {u, v} видно с обеих сторон, даже если в словаре записано один раз."""
    both: Dict[Vertex, Set[Vertex]] = {v: set() for v in adj}
    for u, neighbors in adj.items():
        for v in neighbors:
            if u == v:
                continue
            both[u].add(v)
            both.setdefault(v, set()).add(u)
    return both


def connected_components(graph: Dict[Vertex, Sequence[Vertex]]) -> List[List[Vertex]]:
    """Компоненты связности. Внутри компоненты вершины по возрастанию, если можно."""
    adj = _undirected(_require_adj(graph))
    seen: Set[Vertex] = set()
    components: List[List[Vertex]] = []

    def dfs(start: Vertex) -> List[Vertex]:
        stack = [start]
        seen.add(start)
        found = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
                    found.append(v)
        return found

    vertices = list(adj)
    try:
        vertices.sort()
    except TypeError:
        pass

    for vertex in vertices:
        if vertex not in seen:
            part = dfs(vertex)
            try:
                part.sort()
            except TypeError:
                pass
            components.append(part)
    return components


if __name__ == "__main__":
    sample = {0: [1], 1: [0, 2], 2: [1], 3: []}
    print(connected_components(sample))
