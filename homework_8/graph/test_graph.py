"""Тесты для задачи 1: компоненты связности."""

import unittest

from homework_8.graph.solution import connected_components


class TestConnectedComponents(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(connected_components({}), [])

    def test_single_isolated(self):
        self.assertEqual(connected_components({0: []}), [[0]])

    def test_several_isolated(self):
        self.assertEqual(connected_components({0: [], 1: [], 2: []}), [[0], [1], [2]])

    def test_one_edge_listed_both_ways(self):
        self.assertEqual(connected_components({0: [1], 1: [0]}), [[0, 1]])

    def test_one_edge_listed_one_way(self):
        # неориентированный: ребро достаточно записать с одной стороны
        self.assertEqual(connected_components({0: [1]}), [[0, 1]])
        self.assertEqual(connected_components({1: [0]}), [[0, 1]])

    def test_path_of_three(self):
        graph = {0: [1], 1: [0, 2], 2: [1]}
        self.assertEqual(connected_components(graph), [[0, 1, 2]])

    def test_two_components(self):
        graph = {0: [1], 1: [0], 2: [3], 3: [2]}
        self.assertEqual(connected_components(graph), [[0, 1], [2, 3]])

    def test_component_and_isolated(self):
        graph = {0: [1], 1: [0, 2], 2: [1], 3: []}
        self.assertEqual(connected_components(graph), [[0, 1, 2], [3]])

    def test_complete_triangle(self):
        graph = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
        self.assertEqual(connected_components(graph), [[0, 1, 2]])

    def test_undirected_cycle(self):
        graph = {0: [1], 1: [2], 2: [0]}
        self.assertEqual(connected_components(graph), [[0, 1, 2]])

    def test_self_loop_is_one_vertex(self):
        self.assertEqual(connected_components({0: [0]}), [[0]])
        self.assertEqual(connected_components({0: [0, 1], 1: []}), [[0, 1]])

    def test_neighbor_not_in_keys(self):
        self.assertEqual(connected_components({0: [1, 2]}), [[0, 1, 2]])

    def test_star(self):
        graph = {0: [1, 2, 3], 1: [0], 2: [0], 3: [0]}
        self.assertEqual(connected_components(graph), [[0, 1, 2, 3]])

    def test_string_vertices(self):
        graph = {"a": ["b"], "b": ["a"], "c": []}
        self.assertEqual(connected_components(graph), [["a", "b"], ["c"]])

    def test_duplicate_neighbors(self):
        graph = {0: [1, 1, 1], 1: [0]}
        self.assertEqual(connected_components(graph), [[0, 1]])

    def test_does_not_mutate_input(self):
        graph = {0: [1], 1: [0], 2: []}
        original = {0: [1], 1: [0], 2: []}
        connected_components(graph)
        self.assertEqual(graph, original)

    def test_invalid_graph_type(self):
        with self.assertRaises(TypeError):
            connected_components([0, 1])
        with self.assertRaises(TypeError):
            connected_components("ab")
        with self.assertRaises(TypeError):
            connected_components(None)

    def test_invalid_neighbors_type(self):
        with self.assertRaises(TypeError):
            connected_components({0: 1})
        with self.assertRaises(TypeError):
            connected_components({0: {1}})

    def test_invalid_vertex(self):
        with self.assertRaises(TypeError):
            connected_components({True: []})
        with self.assertRaises(TypeError):
            connected_components({0: [None]})
        with self.assertRaises(TypeError):
            connected_components({0: [[1]]})

    def test_random_graph_matches_union_find(self):
        import random

        rng = random.Random(1)
        n, m = 30, 40
        graph = {i: [] for i in range(n)}
        edges = []
        for _ in range(m):
            a, b = rng.randrange(n), rng.randrange(n)
            if a == b:
                continue
            graph[a].append(b)
            edges.append((a, b))

        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in edges:
            union(a, b)

        got = {frozenset(c) for c in connected_components(graph)}
        expect = {}
        for i in range(n):
            expect.setdefault(find(i), []).append(i)
        self.assertEqual(got, {frozenset(v) for v in expect.values()})


if __name__ == "__main__":
    unittest.main()
