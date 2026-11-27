"""Тесты для задачи 3: heapsort на месте."""

import unittest
from unittest.mock import patch

from homework_7.heapsort.solution import heapsort


class TestHeapsort(unittest.TestCase):
    def test_small_unsorted(self):
        data = [4, 1, 3, 2]
        self.assertEqual(heapsort(data), [1, 2, 3, 4])
        self.assertEqual(data, [1, 2, 3, 4])

    def test_empty_and_single(self):
        empty = []
        self.assertEqual(heapsort(empty), [])
        one = [7]
        self.assertEqual(heapsort(one), [7])

    def test_already_sorted(self):
        data = [1, 2, 3, 4]
        self.assertEqual(heapsort(data), [1, 2, 3, 4])

    def test_reversed(self):
        data = [9, 7, 4, 1]
        self.assertEqual(heapsort(data), [1, 4, 7, 9])

    def test_duplicates_and_negatives(self):
        data = [2, -1, 2, 0, -1]
        self.assertEqual(heapsort(data), [-1, -1, 0, 2, 2])

    def test_inplace_same_object(self):
        data = [5, 1, 4]
        self.assertIs(heapsort(data), data)

    def test_odd_length(self):
        data = [4, 1, 5, 2, 3]
        self.assertEqual(heapsort(data), [1, 2, 3, 4, 5])

    def test_matches_builtin_sorted(self):
        data = [10, 1, 9, 2, 8, 3, 7, 0]
        expect = sorted(data)
        self.assertEqual(heapsort(data), expect)

    def test_does_not_call_sorted(self):
        with patch("builtins.sorted", side_effect=AssertionError("sorted запрещён")):
            self.assertEqual(heapsort([3, 1, 2]), [1, 2, 3])

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            heapsort((3, 1, 2))
        with self.assertRaises(TypeError):
            heapsort([1, True])
        with self.assertRaises(TypeError):
            heapsort([1, 2.5])


if __name__ == "__main__":
    unittest.main()
