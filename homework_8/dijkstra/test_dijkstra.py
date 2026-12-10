"""Тесты для задачи 2: алгоритм Дейкстры."""

import unittest

from homework_8.dijkstra.solution import dijkstra


class TestDijkstra(unittest.TestCase):
    def test_example_from_readme(self):
        graph = {
            0: [(1, 4), (2, 1)],
            1: [(3, 1)],
            2: [(1, 2), (3, 5)],
            3: [],
        }
        dist = dijkstra(graph, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], 3)
        self.assertEqual(dist[2], 1)
        self.assertEqual(dist[3], 4)

    def test_single_vertex(self):
        self.assertEqual(dijkstra({0: []}, 0), {0: 0.0})

    def test_two_vertices_one_edge(self):
        dist = dijkstra({0: [(1, 5)], 1: []}, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], 5)

    def test_unreachable(self):
        dist = dijkstra({0: [(1, 1)], 1: [], 2: []}, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], 1)
        self.assertEqual(dist[2], float("inf"))

    def test_start_in_the_middle(self):
        graph = {
            0: [(1, 1)],
            1: [(2, 1)],
            2: [],
        }
        dist = dijkstra(graph, 1)
        self.assertEqual(dist[0], float("inf"))
        self.assertEqual(dist[1], 0)
        self.assertEqual(dist[2], 1)

    def test_zero_weight(self):
        dist = dijkstra({0: [(1, 0)], 1: [(2, 0)], 2: []}, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], 0)
        self.assertEqual(dist[2], 0)

    def test_chooses_shorter_of_two_paths(self):
        graph = {
            0: [(1, 10), (2, 1)],
            1: [],
            2: [(1, 1)],
        }
        dist = dijkstra(graph, 0)
        self.assertEqual(dist[1], 2)

    def test_neighbor_not_listed_as_key(self):
        dist = dijkstra({0: [(1, 3)]}, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], 3)

    def test_does_not_mutate_input(self):
        graph = {0: [(1, 2)], 1: []}
        original = {0: [(1, 2)], 1: []}
        dijkstra(graph, 0)
        self.assertEqual(graph, original)

    def test_string_vertices(self):
        graph = {"a": [("b", 2)], "b": [("c", 3)], "c": []}
        dist = dijkstra(graph, "a")
        self.assertEqual(dist["c"], 5)

    def test_disconnected_start_only(self):
        dist = dijkstra({0: [], 1: [(2, 1)], 2: []}, 0)
        self.assertEqual(dist[0], 0)
        self.assertEqual(dist[1], float("inf"))
        self.assertEqual(dist[2], float("inf"))

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            dijkstra({0: [(1, -1)], 1: []}, 0)

    def test_missing_start(self):
        with self.assertRaises(ValueError):
            dijkstra({0: []}, 1)
        with self.assertRaises(ValueError):
            dijkstra({}, 0)

    def test_invalid_graph_type(self):
        with self.assertRaises(TypeError):
            dijkstra([(0, 1, 2)], 0)
        with self.assertRaises(TypeError):
            dijkstra(None, 0)

    def test_invalid_edge(self):
        with self.assertRaises(TypeError):
            dijkstra({0: [1]}, 0)
        with self.assertRaises(TypeError):
            dijkstra({0: [(1,)]}, 0)
        with self.assertRaises(TypeError):
            dijkstra({0: [(1, "x")]}, 0)
        with self.assertRaises(TypeError):
            dijkstra({0: [(True, 1)]}, 0)

    def test_bool_start(self):
        with self.assertRaises(TypeError):
            dijkstra({0: []}, True)

    def test_large_int_stays_exact(self):
        w = 2 ** 60
        graph = {0: [(1, w), (2, w)], 1: [(3, 1)], 2: [(3, 3)], 3: []}
        dist = dijkstra(graph, 0)
        self.assertEqual(dist[3], w + 1)
        self.assertIsInstance(dist[3], int)

    def test_non_finite_weight(self):
        for bad in (float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                dijkstra({0: [(1, bad)], 1: []}, 0)

    def test_parallel_edges_and_cycles(self):
        self.assertEqual(dijkstra({0: [(1, 5), (1, 2)], 1: []}, 0)[1], 2)
        dist = dijkstra({0: [(1, 1)], 1: [(0, 1), (2, 5)], 2: []}, 0)
        self.assertEqual(dist[2], 6)
        dist = dijkstra({0: [(1, 0)], 1: [(0, 0), (2, 1)], 2: []}, 0)
        self.assertEqual(dist[2], 1)


if __name__ == "__main__":
    unittest.main()
