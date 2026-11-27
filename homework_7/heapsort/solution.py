"""Задача 3. Heapsort по возрастанию, на месте, без heapq/sorted/list.sort.

Подробное объяснение, сложность, эксперимент:
см. README.md
"""

import time
from typing import List


def _sift_down_max(a: List[int], i: int, n: int) -> None:
    """Опускаем a[i] в max-heap на префиксе длины n."""
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < n and a[left] > a[largest]:
            largest = left
        if right < n and a[right] > a[largest]:
            largest = right
        if largest == i:
            break
        a[i], a[largest] = a[largest], a[i]
        i = largest


def heapsort(arr: List[int]) -> List[int]:
    """Сортирует список по возрастанию на месте и возвращает его же."""
    if not isinstance(arr, list):
        raise TypeError(
            f"ожидался list, получено: {type(arr).__name__}"
        )
    for item in arr:
        if not isinstance(item, int) or isinstance(item, bool):
            raise TypeError(
                f"элементы должны быть целыми числами, получено: {item!r}"
            )

    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down_max(arr, i, n)
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down_max(arr, 0, end)
    return arr


def compare_times(n: int = 15000):
    """Секунды: heapsort, mergesort из ДЗ-6, встроенный sorted."""
    import random

    from homework_6.compare.solution import mergesort

    data = [random.randrange(10 ** 9) for _ in range(n)]

    a = list(data)
    start = time.perf_counter()
    heapsort(a)
    t_heap = time.perf_counter() - start

    start = time.perf_counter()
    mergesort(data)
    t_merge = time.perf_counter() - start

    start = time.perf_counter()
    sorted(data)
    t_sorted = time.perf_counter() - start

    return t_heap, t_merge, t_sorted


if __name__ == "__main__":
    sample = [4, 1, 3, 2]
    heapsort(sample)
    print("sorted inplace:", sample)
    for size in (2000, 8000, 15000):
        th, tm, ts = compare_times(size)
        print(f"n={size:5d}  heapsort={th:.4f}s  mergesort={tm:.4f}s  sorted={ts:.4f}s")
