"""Тесты для задачи 1: два способа собрать min-heap."""

import unittest

from homework_7.makeheap.solution import compare_times, makeheap, makeheap_n_log_n


def _is_min_heap(a):
    n = len(a)
    for i in range(n):
        left, right = 2 * i + 1, 2 * i + 2
        if left < n and a[left] < a[i]:
            return False
        if right < n and a[right] < a[i]:
            return False
    return True


class TestMakeheap(unittest.TestCase):
    def test_empty_and_single(self):
        self.assertEqual(makeheap([]), [])
        self.assertEqual(makeheap_n_log_n([]), [])
        self.assertEqual(makeheap([7]), [7])
        self.assertEqual(makeheap_n_log_n([7]), [7])

    def test_small_example(self):
        data = [5, 3, 8, 1, 2]
        for heap in (makeheap(data), makeheap_n_log_n(data)):
            self.assertTrue(_is_min_heap(heap))
            self.assertEqual(sorted(heap), sorted(data))
            self.assertEqual(heap[0], 1)

    def test_already_heap(self):
        data = [1, 3, 2, 7, 4]
        self.assertTrue(_is_min_heap(data))
        self.assertTrue(_is_min_heap(makeheap(data)))
        self.assertTrue(_is_min_heap(makeheap_n_log_n(data)))

    def test_reversed(self):
        data = [9, 8, 7, 6, 5]
        for heap in (makeheap(data), makeheap_n_log_n(data)):
            self.assertTrue(_is_min_heap(heap))
            self.assertEqual(heap[0], 5)

    def test_duplicates_and_negatives(self):
        data = [2, -1, 2, 0, -1]
        for heap in (makeheap(data), makeheap_n_log_n(data)):
            self.assertTrue(_is_min_heap(heap))
            self.assertEqual(sorted(heap), sorted(data))

    def test_same_multiset(self):
        data = [10, 1, 9, 2, 8, 3, 7]
        h1 = makeheap(data)
        h2 = makeheap_n_log_n(data)
        self.assertEqual(sorted(h1), sorted(data))
        self.assertEqual(sorted(h2), sorted(data))
        self.assertTrue(_is_min_heap(h1))
        self.assertTrue(_is_min_heap(h2))

    def test_does_not_mutate_input(self):
        data = [4, 1, 3]
        original = list(data)
        makeheap(data)
        makeheap_n_log_n(data)
        self.assertEqual(data, original)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            makeheap(123)
        with self.assertRaises(TypeError):
            makeheap_n_log_n("12")
        with self.assertRaises(TypeError):
            makeheap([1, True])
        with self.assertRaises(TypeError):
            makeheap_n_log_n([1, 2.5])

    def test_linear_not_slower_on_large(self):
        """На большом убывающем массиве линейный способ быстрее N insert."""
        t_slow, t_fast = compare_times(25000)
        self.assertGreater(
            t_slow,
            t_fast,
            f"ждали линейный быстрее insert: nlogn={t_slow:.4f}s linear={t_fast:.4f}s",
        )


if __name__ == "__main__":
    unittest.main()
