"""Тесты для задачи 2: k-й максимум через min-heap."""

import unittest
from unittest.mock import patch

from homework_7.kth.solution import kth_largest, kth_largest_heapq


class TestKthMinheap(unittest.TestCase):
    def test_examples_from_statement(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(kth_largest_heapq([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
        self.assertEqual(kth_largest_heapq([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)

    def test_k_one_is_maximum(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 1), 6)
        self.assertEqual(kth_largest_heapq([3, 2, 1, 5, 6, 4], 1), 6)

    def test_k_n_is_minimum(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 6), 1)
        self.assertEqual(kth_largest_heapq([3, 2, 1, 5, 6, 4], 6), 1)

    def test_single_and_equals(self):
        self.assertEqual(kth_largest([9], 1), 9)
        self.assertEqual(kth_largest([4, 4, 4, 4], 2), 4)
        self.assertEqual(kth_largest_heapq([4, 4, 4, 4], 3), 4)

    def test_negatives(self):
        self.assertEqual(kth_largest([-1, -7, 3, 0], 2), 0)
        self.assertEqual(kth_largest_heapq([-1, -7, 3, 0], 2), 0)

    def test_both_implementations_match(self):
        data = [7, 1, 4, 9, 2, 4, 8]
        for k in range(1, len(data) + 1):
            self.assertEqual(kth_largest(data, k), kth_largest_heapq(data, k))

    def test_does_not_mutate_input(self):
        data = [3, 2, 1, 5, 6, 4]
        original = list(data)
        kth_largest(data, 2)
        kth_largest_heapq(data, 2)
        self.assertEqual(data, original)

    def test_manual_does_not_call_sorted(self):
        with patch("builtins.sorted", side_effect=AssertionError("sorted запрещён")):
            self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)

    def test_k_out_of_range(self):
        with self.assertRaises(ValueError):
            kth_largest([1, 2, 3], 0)
        with self.assertRaises(ValueError):
            kth_largest_heapq([1, 2, 3], 4)
        with self.assertRaises(ValueError):
            kth_largest([], 1)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            kth_largest("123", 1)
        with self.assertRaises(TypeError):
            kth_largest([1, 2], 1.0)
        with self.assertRaises(TypeError):
            kth_largest([1, True], 1)
        with self.assertRaises(TypeError):
            kth_largest_heapq([1, 2], True)


if __name__ == "__main__":
    unittest.main()
