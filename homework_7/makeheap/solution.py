"""Задача 1. Два способа собрать min-heap: O(N log N) и O(N).

Подробное объяснение, сложность и визуализация:
см. README.md и сложность.md
"""

import time
from typing import Iterable, List, Sequence, Tuple, Union


def _to_int_list(seq: Union[Sequence, Iterable]) -> List[int]:
    if isinstance(seq, (str, bytes, bytearray)):
        raise TypeError(
            f"ожидалась последовательность целых, получено: {type(seq).__name__}"
        )
    if not isinstance(seq, Iterable):
        raise TypeError(
            f"ожидалась последовательность целых, получено: {type(seq).__name__}"
        )
    values = list(seq)
    for item in values:
        if not isinstance(item, int) or isinstance(item, bool):
            raise TypeError(
                f"элементы должны быть целыми числами, получено: {item!r}"
            )
    return values


def _sift_up(a: List[int], i: int) -> None:
    """Поднимаем a[i], пока он меньше родителя (min-heap, как на лекции)."""
    while i > 0:
        parent = (i - 1) // 2
        if a[i] >= a[parent]:
            break
        a[i], a[parent] = a[parent], a[i]
        i = parent


def _sift_down(a: List[int], i: int, n: int) -> None:
    """Опускаем a[i] к меньшему ребёнку, пока свойство кучи не восстановится."""
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        smallest = i
        if left < n and a[left] < a[smallest]:
            smallest = left
        if right < n and a[right] < a[smallest]:
            smallest = right
        if smallest == i:
            break
        a[i], a[smallest] = a[smallest], a[i]
        i = smallest


def makeheap_n_log_n(arr: Union[Sequence, Iterable]) -> List[int]:
    """Min-heap за O(N log N): N раз insert + sift_up. Как makeheap на лекции."""
    heap: List[int] = []
    for value in _to_int_list(arr):
        heap.append(value)
        _sift_up(heap, len(heap) - 1)
    return heap


def makeheap(arr: Union[Sequence, Iterable]) -> List[int]:
    """Min-heap за O(N): sift_down с последнего внутреннего узла."""
    heap = _to_int_list(arr)
    n = len(heap)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(heap, i, n)
    return heap


def compare_times(n: int = 40000) -> Tuple[float, float]:
    """Секунды: (makeheap_n_log_n, makeheap).

    Берём убывающий ряд: каждый insert нового минимума делает sift_up
    до корня, это как раз худший O(N log N). Линейный способ всё равно O(N).
    """
    data = list(range(n, 0, -1))
    start = time.perf_counter()
    makeheap_n_log_n(data)
    t_slow = time.perf_counter() - start
    start = time.perf_counter()
    makeheap(data)
    t_fast = time.perf_counter() - start
    return t_slow, t_fast


if __name__ == "__main__":
    sample = [5, 3, 8, 1, 2]
    print("n log n:", makeheap_n_log_n(sample))
    print("linear: ", makeheap(sample))
    t1, t2 = compare_times(30000)
    print(f"n=30000  insert={t1:.4f}s  linear={t2:.4f}s")
