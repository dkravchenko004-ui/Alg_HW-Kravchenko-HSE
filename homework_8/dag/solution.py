"""Задача 3. Цикл в ориентированном графе или топологическая сортировка.

Подробное объяснение, сложность и визуализация:
см. README.md
"""

from typing import Dict, Hashable, List, Optional, Sequence, Tuple


Vertex = Hashable
WHITE, GRAY, BLACK = 0, 1, 2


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


def _require_directed(graph: object) -> Dict[Vertex, List[Vertex]]:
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


def analyze_dag(
    graph: Dict[Vertex, Sequence[Vertex]],
) -> Tuple[str, List[Vertex]]:
    """Если есть цикл — ('cycle', [v, ..., v]). Иначе — ('topo', порядок).

    Те же три цвета, что на лекции, но стек явный: длинная цепочка
    не упирается в лимит рекурсии.
    """
    adj = _require_directed(graph)
    color = {v: WHITE for v in adj}
    order: List[Vertex] = []

    vertices = list(adj)
    try:
        vertices.sort()
    except TypeError:
        pass

    for start in vertices:
        if color[start] != WHITE:
            continue
        color[start] = GRAY
        stack = [start]
        nxt = {start: 0}
        while stack:
            u = stack[-1]
            neighbors = adj[u]
            i = nxt[u]
            if i < len(neighbors):
                nxt[u] = i + 1
                v = neighbors[i]
                if color[v] == WHITE:
                    color[v] = GRAY
                    stack.append(v)
                    nxt[v] = 0
                elif color[v] == GRAY:
                    idx = stack.index(v)
                    return "cycle", stack[idx:] + [v]
            else:
                stack.pop()
                color[u] = BLACK
                order.append(u)

    order.reverse()
    return "topo", order


def has_cycle(graph: Dict[Vertex, Sequence[Vertex]]) -> bool:
    kind, _ = analyze_dag(graph)
    return kind == "cycle"


def find_cycle(
    graph: Dict[Vertex, Sequence[Vertex]],
) -> Optional[List[Vertex]]:
    kind, payload = analyze_dag(graph)
    return payload if kind == "cycle" else None


def topological_sort(
    graph: Dict[Vertex, Sequence[Vertex]],
) -> List[Vertex]:
    kind, payload = analyze_dag(graph)
    if kind == "cycle":
        raise ValueError("граф содержит цикл, топологическая сортировка невозможна")
    return payload


if __name__ == "__main__":
    print(analyze_dag({0: [1], 1: [2], 2: [0]}))
    print(analyze_dag({0: [1], 1: [2], 2: []}))
