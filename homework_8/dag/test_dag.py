"""Тесты для задачи 3: цикл или топологическая сортировка."""

import unittest

from homework_8.dag.solution import (
    analyze_dag,
    find_cycle,
    has_cycle,
    topological_sort,
)


def _edges_of(graph):
    for u, neighbors in graph.items():
        for v in neighbors:
            yield u, v


def _is_valid_topo(graph, order):
    pos = {v: i for i, v in enumerate(order)}
    for u, v in _edges_of(graph):
        if u not in pos or v not in pos:
            return False
        if pos[u] >= pos[v]:
            return False
    vertices = set(graph)
    for u, neighbors in graph.items():
        vertices.update(neighbors)
    return set(order) == vertices and len(order) == len(vertices)


def _is_cycle(graph, cycle):
    if not cycle or cycle[0] != cycle[-1] or len(cycle) < 2:
        return False
    adj = {u: set(neighbors) for u, neighbors in graph.items()}
    for u, neighbors in graph.items():
        for v in neighbors:
            adj.setdefault(v, set())
    for a, b in zip(cycle, cycle[1:]):
        if b not in adj.get(a, set()):
            return False
    return True


class TestAnalyzeDag(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(analyze_dag({}), ("topo", []))

    def test_single_vertex(self):
        self.assertEqual(analyze_dag({0: []}), ("topo", [0]))

    def test_path(self):
        graph = {0: [1], 1: [2], 2: []}
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertEqual(order, [0, 1, 2])
        self.assertTrue(_is_valid_topo(graph, topological_sort(graph)))

    def test_diamond(self):
        graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertTrue(_is_valid_topo(graph, order))
        self.assertEqual(order[0], 0)
        self.assertEqual(order[-1], 3)

    def test_two_components(self):
        graph = {0: [1], 1: [], 2: [3], 3: []}
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertTrue(_is_valid_topo(graph, order))

    def test_simple_cycle(self):
        graph = {0: [1], 1: [2], 2: [0]}
        kind, cycle = analyze_dag(graph)
        self.assertEqual(kind, "cycle")
        self.assertTrue(_is_cycle(graph, cycle))
        self.assertTrue(has_cycle(graph))
        self.assertEqual(find_cycle(graph), cycle)

    def test_self_loop(self):
        graph = {0: [0]}
        kind, cycle = analyze_dag(graph)
        self.assertEqual(kind, "cycle")
        self.assertEqual(cycle, [0, 0])
        self.assertTrue(_is_cycle(graph, cycle))

    def test_cycle_in_one_component(self):
        graph = {0: [1], 1: [0], 2: [3], 3: []}
        kind, cycle = analyze_dag(graph)
        self.assertEqual(kind, "cycle")
        self.assertTrue(_is_cycle(graph, cycle))

    def test_back_edge_not_from_start(self):
        graph = {0: [1], 1: [2], 2: [1]}
        kind, cycle = analyze_dag(graph)
        self.assertEqual(kind, "cycle")
        self.assertTrue(_is_cycle(graph, cycle))
        self.assertIn(1, cycle)
        self.assertIn(2, cycle)

    def test_cross_edge_is_not_cycle(self):
        # 0 -> 1, 0 -> 2, 1 -> 2: ребро 1->2 не обратное
        graph = {0: [1, 2], 1: [2], 2: []}
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertTrue(_is_valid_topo(graph, order))

    def test_neighbor_not_in_keys(self):
        graph = {0: [1]}
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertEqual(order, [0, 1])

    def test_topo_raises_on_cycle(self):
        with self.assertRaises(ValueError):
            topological_sort({0: [1], 1: [0]})
        self.assertIsNone(find_cycle({0: [1], 1: []}))
        self.assertFalse(has_cycle({0: [1], 1: []}))

    def test_does_not_mutate_input(self):
        graph = {0: [1], 1: [2], 2: []}
        original = {0: [1], 1: [2], 2: []}
        analyze_dag(graph)
        self.assertEqual(graph, original)

    def test_string_vertices(self):
        graph = {"a": ["b"], "b": ["c"], "c": ["a"]}
        kind, cycle = analyze_dag(graph)
        self.assertEqual(kind, "cycle")
        self.assertTrue(_is_cycle(graph, cycle))

    def test_invalid_graph_type(self):
        with self.assertRaises(TypeError):
            analyze_dag([0, 1])
        with self.assertRaises(TypeError):
            analyze_dag(None)

    def test_invalid_neighbors(self):
        with self.assertRaises(TypeError):
            analyze_dag({0: 1})
        with self.assertRaises(TypeError):
            analyze_dag({0: [None]})
        with self.assertRaises(TypeError):
            analyze_dag({True: []})

    def test_long_chain(self):
        n = 2000
        graph = {i: [i + 1] for i in range(n - 1)}
        graph[n - 1] = []
        kind, order = analyze_dag(graph)
        self.assertEqual(kind, "topo")
        self.assertEqual(order, list(range(n)))
        self.assertEqual(topological_sort(graph), list(range(n)))


if __name__ == "__main__":
    unittest.main()
