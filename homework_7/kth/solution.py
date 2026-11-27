"""Задача 2. k-й по величине через min-heap: своя куча и heapq.

Подробное объяснение, сложность и визуализация:
см. README.md
"""

import heapq
from typing import Iterable, List, Sequence, Union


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


def _require_k(k: object) -> int:
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError(f"k должно быть целым числом, получено: {type(k).__name__}")
    return k


def _sift_up(a: List[int], i: int) -> None:
    while i > 0:
        parent = (i - 1) // 2
        if a[i] >= a[parent]:
            break
        a[i], a[parent] = a[parent], a[i]
        i = parent


def _sift_down(a: List[int], i: int) -> None:
    n = len(a)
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


def _push(heap: List[int], value: int) -> None:
    heap.append(value)
    _sift_up(heap, len(heap) - 1)


def _pop_min(heap: List[int]) -> int:
    if len(heap) == 1:
        return heap.pop()
    smallest = heap[0]
    heap[0] = heap.pop()
    _sift_down(heap, 0)
    return smallest


def _kth_from_stream(values: List[int], k: int, push, pop) -> int:
    """Min-heap размера k: в нём k максимумов, в корне — k-й по величине."""
    heap: List[int] = []
    for value in values:
        push(heap, value)
        if len(heap) > k:
            pop(heap)
    return heap[0]


def kth_largest(nums: Union[Sequence, Iterable], k: int) -> int:
    """k-й максимум, куча своя. Без heapq и без полной сортировки."""
    values = _to_int_list(nums)
    k = _require_k(k)
    n = len(values)
    if n == 0:
        raise ValueError("массив пуст")
    if k < 1 or k > n:
        raise ValueError(f"k должно быть от 1 до {n}, получено: {k}")
    return _kth_from_stream(values, k, _push, _pop_min)


def kth_largest_heapq(nums: Union[Sequence, Iterable], k: int) -> int:
    """Тот же алгоритм, операции кучи из heapq."""
    values = _to_int_list(nums)
    k = _require_k(k)
    n = len(values)
    if n == 0:
        raise ValueError("массив пуст")
    if k < 1 or k > n:
        raise ValueError(f"k должно быть от 1 до {n}, получено: {k}")
    return _kth_from_stream(values, k, heapq.heappush, heapq.heappop)


if __name__ == "__main__":
    print(kth_largest([3, 2, 1, 5, 6, 4], 2))
    print(kth_largest_heapq([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
